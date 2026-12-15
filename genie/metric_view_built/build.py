"""G3 metric-view-built (Addendum C): the same ICM reference files, served as Unity Catalog
metric views, and a Genie space that reads only those views.

Reads icm/reference/metrics.md, rules.md and schema.md with the G2 parsers, then:

- joins in schema.md (many-to-one)        -> the join tree of each metric view (snowflake)
- metrics with an aggregate               -> measures (definition as comment, name synonyms)
- metric rows without one (row conditions) -> filtered count measures (Active orders, Late lines)
- the fiscal-year rule                    -> a fiscal_year dimension
- segments in rules.md                    -> region_group, shipping_class, priority_account dimensions
- schema columns not used inside a measure -> plain dimensions
- a measure goes to the view of its lowest-grain table (lineitem, orders); a segment rule on
  a table with no measure (customer) gets its own view with a count measure
- the remaining rules (output, ties, dating, customer region, safety) -> the Genie space's one
  short instruction, as in G2, with the fiscal-year line pointing at the dimension

Pages (vocabulary) are not generated: they need an account-level domain and cannot be attached
to a Genie space, so term definitions go into the metric view comments instead.

    python genie/metric_view_built/build.py            # create views + space, export
    python genie/metric_view_built/build.py --dry-run  # print the SQL and payload only
"""

import json
import re
import sys
import time
from pathlib import Path

import yaml
from databricks.sdk import WorkspaceClient
from databricks.sdk.service.sql import StatementState

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE.parent / "icm_built"))
from build import (  # noqa: E402
    code,
    parse_metrics,
    parse_rules,
    parse_schema,
    parse_time,
    translate_metrics,
)
from common import (  # noqa: E402
    create_or_update,
    export_space,
    newid,
    read_ref,
    record_space,
    warehouse_id,
)

TARGET = "icm_bench.dev_blanskiy_bench"
SRC = "samples.tpch"
TITLE = "ICM bench G3 metric views"
DESCRIPTION = ("ICM benchmark Addendum C: Genie over Unity Catalog metric views generated "
               "from the ICM reference files. No tables, no pasted rules.")
TABLE_RE = r"\b(lineitem|orders|customer|supplier|partsupp|part|nation|region)\.(\w+)"
GRAIN_ORDER = ["lineitem", "orders", "partsupp", "customer", "supplier", "part", "nation", "region"]


def tables_in(sql):
    return {t for t, _ in re.findall(TABLE_RE, sql)}


def join_tree(joins):
    """{left: [(right, on_pairs)]} for many-to-one joins only."""
    tree = {}
    for j in joins:
        if "MANY_TO_ONE" not in j["sql"][1]:
            continue
        pairs = re.findall(r"`(\w+)`\.`(\w+)` = `(\w+)`\.`(\w+)`", j["sql"][0])
        tree.setdefault(j["left"]["alias"], []).append((j["right"]["alias"], pairs))
    return tree


def view_joins(root, tree):
    """Nested YAML joins under root, and table -> column path prefix."""
    paths = {root: "source"}

    def walk(table, prefix):
        out = []
        for right, pairs in tree.get(table, []):
            alias = f"dim_{right}"
            path = alias if prefix == "source" else f"{prefix}.{alias}"
            paths[right] = path
            on = " AND ".join(f"{'source' if l == root else alias_of(l, root)}.{lc} = {alias}.{rc}"
                              for l, lc, _, rc in pairs)
            j = {"name": alias, "source": f"{SRC}.{right}", "on": on}
            sub = walk(right, path)
            if sub:
                j["joins"] = sub
            out.append(j)
        return out

    return walk(root, "source"), paths


def alias_of(table, root):
    return "source" if table == root else f"dim_{table}"


def relocate(sql, paths):
    return re.sub(TABLE_RE, lambda m: f"{paths[m.group(1)]}.{m.group(2)}", sql)


def schema_columns(md):
    """table -> listed columns (keys + useful), in file order."""
    cols = {}
    for line in md.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 4 and cells[0].startswith("`"):
            cols[cells[0].strip("`")] = code(cells[2]) + code(cells[3])
    return cols


def build():
    metrics_md, rules_md, schema_md = read_ref("metrics.md"), read_ref("rules.md"), read_ref("schema.md")
    measures, m_filters, fallbacks = translate_metrics(parse_metrics(metrics_md))
    t_expr, t_lines = parse_time(metrics_md)
    r_filters, r_expr, r_lines = parse_rules(rules_md)
    desc, joins = parse_schema(schema_md)
    tree = join_tree(joins)
    columns = schema_columns(schema_md)
    keys = {t: re.findall(r"`(\w+)`", d.split("Key:")[1]) if "Key:" in d else [] for t, d in desc.items()}
    keys = {t: [c.strip(" .,") for c in desc[t].split("Key:")[1].split(",")] for t in desc}

    # Every measure (and row-condition metric, as a filtered count) goes to its lowest-grain table.
    items = [(m["display_name"], m["sql"][0], m["instruction"][0], m["synonyms"]) for m in measures]
    for f in m_filters:
        t = sorted(tables_in(f["sql"][0]), key=GRAIN_ORDER.index)[0]
        key = keys[t][0]
        name = f["display_name"] if f["display_name"].endswith("s") else f["display_name"] + "s"
        expr = (f"COUNT(1) FILTER (WHERE {f['sql'][0]})" if len(keys[t]) > 1
                else f"COUNT(DISTINCT {t}.{key}) FILTER (WHERE {f['sql'][0]})")
        items.append((name, expr, f["instruction"][0], [name.lower(), f["display_name"].lower()]))
    views = {}
    for name, sql, definition, syn in items:
        root = sorted(tables_in(sql), key=GRAIN_ORDER.index)[0]
        views.setdefault(root, []).append((name, sql, definition, syn))
    # A segment rule on a table with no measures gets its own view with a count measure.
    segment_dims = []  # (name, sql, comment)
    for e in t_expr + r_expr:
        segment_dims.append((e["alias"], e["sql"][0], " ".join(e["instruction"])))
    for f in r_filters:
        if "region group" in f["display_name"] or f["display_name"] == "Express shipping":
            continue  # covered by region_group / shipping_class
        segment_dims.append((f["display_name"].lower().rstrip("s").replace(" ", "_"), f["sql"][0],
                             " ".join(f["instruction"])))
        t = sorted(tables_in(f["sql"][0]), key=GRAIN_ORDER.index)[0]
        if t not in views:
            views[t] = [(f"{t.capitalize()} count", f"COUNT(DISTINCT {t}.{keys[t][0]})",
                         f"Number of distinct {t} rows ({desc[t]})", [f"number of {t}s", f"{t}s"])]

    used_in_measures = {c for _, sql, _, _ in items for t, c in re.findall(TABLE_RE, sql)
                        if re.search(rf"(SUM|AVG)\([^)]*\b{t}\.{c}\b", sql)}
    out = {}
    for root, ms in views.items():
        yjoins, paths = view_joins(root, tree)
        dims = []
        for t, prefix in paths.items():
            for c in columns.get(t, []):
                if c in used_in_measures:
                    continue
                note = desc[t]
                if t in ("customer", "nation", "region") and root != "customer":
                    note += " Reached through the order's customer: a sale's region is the customer's region."
                dims.append({"name": c, "expr": f"{prefix}.{c}", "comment": f"{t}.{c}. {note}"})
        for name, sql, comment in segment_dims:
            if tables_in(sql) <= set(paths):
                dims.append({"name": name, "expr": relocate(sql, paths), "comment": comment})
        yms = [{"name": n, "expr": relocate(s, paths), "comment": d, "synonyms": syn[:10]}
               for n, s, d, syn in ms]
        name = f"g3_{root}_metrics"
        out[name] = {"version": "1.1", "source": f"{SRC}.{root}",
                     "comment": f"ICM benchmark G3: metrics on {root}. {desc[root]} Generated from icm/reference.",
                     "joins": yjoins, "dimensions": dims, "measures": yms}
        if not yjoins:
            del out[name]["joins"]

    # The one short instruction: G2's lines, with the fiscal-year line naming the dimension.
    lines = []
    for ln in r_lines + t_lines:
        if ln.startswith("A year is a FISCAL year"):
            ln = ('A year is a FISCAL year unless the question says "calendar year": filter with '
                  "the fiscal_year dimension = <year>, not a date range.")
        lines.append(ln)
    for name, definition, sql_text in fallbacks:
        lines.append(f"{name}: {definition}. SQL: {sql_text.replace('`', '')}")
    lines.append("When a question names a metric, use MEASURE() of the measure with that name or synonym, "
                 "and the matching dimensions; never recompute a metric from raw columns.")
    space = {
        "version": 2,
        "data_sources": {"tables": [{"identifier": f"{TARGET}.{n}"} for n in sorted(out)]},
        "instructions": {"text_instructions": [{"id": newid(), "content": ["\n".join(f"- {l}" for l in lines)]}]},
    }
    return out, space


def ddl(name, spec):
    body = yaml.safe_dump(spec, sort_keys=False, width=1000, allow_unicode=True)
    return f"CREATE OR REPLACE VIEW {TARGET}.{name}\nWITH METRICS\nLANGUAGE YAML\nAS $$\n{body}$$"


def run_sql(w, sql):
    r = w.statement_execution.execute_statement(statement=sql, warehouse_id=warehouse_id(), wait_timeout="50s")
    while r.status.state in (StatementState.PENDING, StatementState.RUNNING):
        time.sleep(1)
        r = w.statement_execution.get_statement(r.statement_id)
    if r.status.state != StatementState.SUCCEEDED:
        raise RuntimeError(f"{r.status.error}")
    return r


if __name__ == "__main__":
    views, space = build()
    if "--dry-run" in sys.argv:
        for n, s in views.items():
            print(ddl(n, s), "\n")
        print(json.dumps(space, indent=2))
        sys.exit(0)
    w = WorkspaceClient()
    (HERE / "views").mkdir(exist_ok=True)
    for n, s in views.items():
        sql = ddl(n, s)
        (HERE / "views" / f"{n}.sql").write_text(sql + "\n", encoding="utf-8")
        run_sql(w, sql)
        print("created metric view", f"{TARGET}.{n}")
    space_id = create_or_update(TITLE, DESCRIPTION, space)
    export_space(space_id, HERE / "space.json")
    record_space("g3_metric_views", TITLE, space_id)
