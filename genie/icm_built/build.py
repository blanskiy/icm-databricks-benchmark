"""G2 ICM-built: every piece of the reference files goes in its proper Genie place.

Reads icm/reference/metrics.md, rules.md and schema.md and builds the space:

- metrics table rows with an aggregate  -> SQL measures (sql_snippets.measures)
- metrics table rows without one        -> SQL filters  (sql_snippets.filters)
- the fiscal-year rule                  -> SQL expression
- segments in rules.md                  -> filters (+ a region-group expression)
- joins in schema.md                    -> join_specs; table grains -> table descriptions
- everything else (output format, tie-breaks, customer region, dating rules,
  safety)                               -> one short text instruction

No example SQL: the measures already carry each single-metric snippet.
Rerunnable: the space is found by title and updated, so a change to the
reference files flows into Genie by running this script again. That is the
ICM claim the benchmark tests.

    python genie/icm_built/build.py            # build, create/update, export
    python genie/icm_built/build.py --dry-run  # print the payload only
"""

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import (  # noqa: E402
    create_or_update,
    export_space,
    newid,
    read_ref,
    record_space,
    sort_ids,
    table_sources,
)

TITLE = "ICM bench G2 ICM-built"
DESCRIPTION = ("ICM benchmark arm G2: TPC-H tables with metrics, segments and joins "
               "generated from the ICM reference files into Genie measures, filters and joins.")

# TPC-H column prefix -> table. Used to qualify bare columns from the .md files.
PREFIX = {"ps": "partsupp", "l": "lineitem", "o": "orders", "c": "customer",
          "s": "supplier", "p": "part", "n": "nation", "r": "region"}
AGG = re.compile(r"\b(SUM|COUNT_IF|COUNT|AVG|MIN|MAX)\s*\(", re.I)


def qualify(sql: str) -> str:
    """Prefix bare TPC-H columns with their table: l_shipdate -> lineitem.l_shipdate."""
    def rep(m):
        col = m.group(0)
        return f"{PREFIX[col.split('_')[0]]}.{col}"
    return re.sub(r"(?<![.\w])(ps|l|o|c|s|p|n|r)_[a-z]+\b", rep, sql)


def code(text: str) -> list[str]:
    return re.findall(r"`([^`]+)`", text)


def slug(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", name.lower()).strip("_")


def wrap_aggs(sql: str, cond: str) -> str:
    """Apply a row condition inside every aggregate: SUM(x) -> SUM(CASE WHEN c THEN x END)."""
    out, i = "", 0
    for m in AGG.finditer(sql):
        start = m.end()
        depth, j = 1, start
        while depth:
            depth += {"(": 1, ")": -1}.get(sql[j], 0)
            j += 1
        arg = sql[start:j - 1].strip()
        fn = m.group(1).upper()
        if fn == "COUNT_IF":
            new = f"COUNT_IF(({cond}) AND ({arg}))"
        elif fn == "COUNT" and arg == "*":
            new = f"COUNT_IF({cond})"
        elif arg.upper().startswith("DISTINCT "):
            new = f"{fn}(DISTINCT CASE WHEN {cond} THEN {arg[9:]} END)"
        else:
            new = f"{fn}(CASE WHEN {cond} THEN {arg} END)"
        out += sql[i:m.start()] + new
        i = j
    return out + sql[i:]


def parse_metrics(md: str):
    """Rows of the metrics table -> (name, definition, sql_text)."""
    rows = []
    for line in md.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 3 and cells[0] not in ("Metric", "") and not set(cells[0]) <= set("-: "):
            rows.append(tuple(cells))
    return rows


def translate_metrics(rows):
    """Turn metric rows into measures and filters. Returns (measures, filters, fallbacks)."""
    measures, filters, fallbacks = [], [], []
    known = {}  # lower-case metric name -> ("measure", sql, cond) or ("filter", cond)

    for name, definition, sql_text in rows:
        parts = code(sql_text)
        prose = re.sub(r"`[^`]+`", "", sql_text).lower()
        expr = None
        cond = None

        # Pattern: `AGG(...)` where `COND`
        if len(parts) == 2 and " where " in f" {prose} " and AGG.search(parts[0]):
            cond = qualify(parts[1])
            expr = wrap_aggs(qualify(parts[0]), cond)
        # Pattern: `AGG(...)` alone
        elif len(parts) == 1 and AGG.search(parts[0]) and not re.search(r"[a-z]{3,} [a-z]{3,}", prose):
            expr = qualify(parts[0])
        # Pattern: a row condition alone -> filter
        elif len(parts) == 1 and not AGG.search(parts[0]) and re.search(r"[<>=]| IN ", parts[0]):
            cond = qualify(parts[0])
            filters.append({"id": newid(), "display_name": name, "sql": [cond],
                            "instruction": [definition]})
            known[name.lower()] = ("filter", cond)
            known[name.lower() + "s"] = ("filter", cond)
            continue
        else:
            # Pattern: built from other metrics, e.g. "net revenue − `SUM(...)`" or
            # "`1 - late lines / all lines`". Substitute known names, keep the
            # referenced metric's row condition for every aggregate.
            text = sql_text.split(",")[0].split(" over ")[0]
            text = text.replace("−", "-").replace("`", "")
            inherited = None
            for ref, val in sorted(known.items(), key=lambda kv: -len(kv[0])):
                if ref in text.lower():
                    if val[0] == "measure":
                        text = re.sub(re.escape(ref), f"({val[1]})", text, flags=re.I)
                        inherited = inherited or val[2]
                    else:
                        text = re.sub(re.escape(ref), f"COUNT_IF({val[1]})", text, flags=re.I)
            text = re.sub(r"\ball lines\b", "COUNT(*)", text, flags=re.I)
            candidate = qualify(text.strip())
            if re.search(r"[a-z]{4,} [a-z]{4,}", re.sub(r"\w+\.\w+|'[^']*'", "", candidate)):
                fallbacks.append((name, definition, sql_text))
                continue
            if inherited:
                # Wrap only the aggregates that came from this row, not the referenced measure.
                candidate = wrap_aggs_except(candidate, inherited)
            expr = candidate
            cond = inherited

        if expr is None:
            fallbacks.append((name, definition, sql_text))
            continue
        measures.append({"id": newid(), "alias": slug(name), "display_name": name,
                         "synonyms": metric_synonyms(name),
                         "sql": [expr], "instruction": [definition]})
        known[name.lower()] = ("measure", expr, cond)
    return measures, filters, fallbacks


def metric_synonyms(name: str) -> list[str]:
    """Round 2: the words a question uses for a metric, from its metrics.md name.
    'Average order value (AOV)' -> ['average order value', 'aov', 'average order value (aov)']."""
    base = re.sub(r"\s*\(.*?\)", "", name).strip()
    out = [base.lower()] + [a.lower() for a in re.findall(r"\((.*?)\)", name)] + [name.lower()]
    return sorted(set(out))


def wrap_aggs_except(sql: str, cond: str) -> str:
    """Wrap aggregates with the condition, skipping ones already conditioned on it."""
    marker = f"CASE WHEN {cond} THEN"
    out, i = "", 0
    for m in AGG.finditer(sql):
        if m.start() < i:
            continue
        start = m.end()
        depth, j = 1, start
        while depth:
            depth += {"(": 1, ")": -1}.get(sql[j], 0)
            j += 1
        whole = sql[m.start():j]
        if marker in whole or f"COUNT_IF(({cond})" in whole or whole == f"COUNT_IF({cond})":
            out += sql[i:j]
        else:
            out += sql[i:m.start()] + wrap_aggs(whole, cond)
        i = j
    return out + sql[i:]


def parse_time(md: str):
    """Fiscal-year rule -> expression; the other dating rules -> instruction lines."""
    expressions, lines = [], []
    section = md.split("## Time", 1)[1] if "## Time" in md else ""
    # The fiscal-year sentence comes from metrics.md (it was a hard-coded copy until the H5 test).
    fy_text = next((ln.strip()[2:].replace("**", "").split(" FY")[0] for ln in section.splitlines()
                    if "Fiscal year N runs" in ln), "")
    for line in section.splitlines():
        line = line.strip()
        if line.startswith("SQL:") and "YEAR(" in line:
            expressions.append({"id": newid(), "alias": "fiscal_year", "display_name": "Fiscal year",
                                "sql": [qualify(code(line)[0].replace(" = 1995", ""))],
                                "instruction": [fy_text + " 'Year' means fiscal year unless the question says calendar year."]})
        elif line.startswith("- ") and "Fiscal year N runs" not in line:
            lines.append(line[2:].replace("**", ""))
    # Round 1: G2 once filtered "1993" as a calendar date range. Tie the
    # "year means fiscal year" rule to the generated expression, loudly.
    if expressions:
        fy = expressions[0]["sql"][0]
        lines = [(f'A year is a FISCAL year unless the question says "calendar year": '
                  f"filter with {fy} = <year>, not a date range.")
                 if "means fiscal year" in ln else ln for ln in lines]
    return expressions, lines


def parse_rules(md: str):
    """Segments -> filters/expressions; every other rule -> instruction lines."""
    filters, expressions, lines = [], [], []
    section = None
    for raw in md.splitlines():
        line = raw.strip()
        if line.startswith("## "):
            section = line[3:].strip().lower()
            continue
        if not line.startswith("- "):
            continue
        body = line[2:]
        if section == "segments" and body.startswith("**Region groups:**"):
            groups = re.findall(r"(\w+) = ((?:`[^`]+`(?:, )?)+)", body)
            whens = []
            for gname, vals in groups:
                vlist = ", ".join(f"'{v}'" for v in code(vals))
                cond = f"region.r_name IN ({vlist})"
                whens.append(f"WHEN {cond} THEN '{gname}'")
                filters.append({"id": newid(), "display_name": f"{gname} region group", "sql": [cond],
                                "instruction": [f"Customers in the {gname} region group."]})
            expressions.append({"id": newid(), "alias": "region_group", "display_name": "Region group",
                                "sql": ["CASE " + " ".join(whens) + " END"],
                                "instruction": ["Region group of the customer's region (Americas, EMEA, APAC)."]})
        elif section == "segments" and body.startswith("**Priority accounts:**"):
            c = code(body)
            cond = f"{qualify(c[0])} AND customer.c_mktsegment IN ('{c[1]}', '{c[2]}')"
            filters.append({"id": newid(), "display_name": "Priority accounts", "sql": [cond],
                            "instruction": [body.split(":**", 1)[1].strip()]})
        elif section == "segments" and body.startswith("**Express shipping:**"):
            cond = qualify(code(body)[0])
            filters.append({"id": newid(), "display_name": "Express shipping", "sql": [cond],
                            "instruction": ["Express shipping. Everything else is standard shipping."]})
            expressions.append({"id": newid(), "alias": "shipping_class", "display_name": "Shipping class",
                                "sql": [f"CASE WHEN {cond} THEN 'express' ELSE 'standard' END"],
                                "instruction": ["express or standard shipping."]})
        else:
            lines.append(body.replace("**", ""))
    return filters, expressions, lines


def parse_schema(md: str):
    """Table grains -> descriptions; join lines -> join_specs."""
    desc, keys, joins = {}, {}, []
    for line in md.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 4 and cells[0].startswith("`"):
            t = cells[0].strip("`")
            desc[t] = f"Grain: {cells[1]}. Key: {cells[2].replace('`', '')}."
            keys[t] = set(code(cells[2]))
    section = md.split("## Joins", 1)[1] if "## Joins" in md else ""
    for line in section.splitlines():
        for j in code(line):
            pairs = re.findall(r"(\w+)\.(\w+) = (\w+)\.(\w+)", j)
            if not pairs:
                continue
            left, right = pairs[0][0], pairs[0][2]
            rcols = {p[3] for p in pairs}
            lcols = {p[1] for p in pairs}
            if keys.get(right, {None}) <= rcols:
                rt = "MANY_TO_ONE"
            elif keys.get(left, {None}) <= lcols:
                rt = "ONE_TO_MANY"
            else:
                rt = "MANY_TO_MANY"
            cond = " AND ".join(f"`{a}`.`{b}` = `{c}`.`{d}`" for a, b, c, d in pairs)
            joins.append({"id": newid(),
                          "left": {"identifier": f"samples.tpch.{left}", "alias": left},
                          "right": {"identifier": f"samples.tpch.{right}", "alias": right},
                          "sql": [cond, f"--rt=FROM_RELATIONSHIP_TYPE_{rt}--"]})
    return desc, joins


def build():
    metrics_md, rules_md, schema_md = read_ref("metrics.md"), read_ref("rules.md"), read_ref("schema.md")
    measures, m_filters, fallbacks = translate_metrics(parse_metrics(metrics_md))
    t_expr, t_lines = parse_time(metrics_md)
    r_filters, r_expr, r_lines = parse_rules(rules_md)
    desc, joins = parse_schema(schema_md)

    lines = r_lines + t_lines
    # Pieces with no structured Genie place go to the instruction, verbatim.
    for name, definition, sql_text in fallbacks:
        lines.append(f"{name}: {definition}. SQL: {sql_text.replace('`', '')}")
    lines.append("When a question names a metric, use the SQL measure with that name or synonym, "
                 "and the matching filters and expressions; never recompute a metric from raw columns.")

    space = {
        "version": 2,
        "data_sources": {"tables": table_sources(desc)},
        "instructions": {
            "text_instructions": [{"id": newid(), "content": ["\n".join(f"- {l}" for l in lines)]}],
            "join_specs": sort_ids(joins),
            "sql_snippets": {
                "measures": sort_ids(measures),
                "filters": sort_ids(m_filters + r_filters),
                "expressions": sort_ids(t_expr + r_expr),
            },
        },
    }
    return space, fallbacks


if __name__ == "__main__":
    space, fallbacks = build()
    if fallbacks:
        print("fell back to instructions:", [f[0] for f in fallbacks])
    if "--dry-run" in sys.argv:
        print(json.dumps(space, indent=2))
        sys.exit(0)
    space_id = create_or_update(TITLE, DESCRIPTION, space)
    export_space(space_id, Path(__file__).parent / "space.json")
    record_space("g2_icm_built", TITLE, space_id)
