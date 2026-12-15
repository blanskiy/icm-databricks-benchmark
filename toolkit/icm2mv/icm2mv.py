"""icm2mv: turn plain-text business rules into Unity Catalog metric views and a Genie Agent.

You keep your company's metrics, dimensions and joins in a few Markdown files in Git
(the ICM way: plain text, one owner per file, reviewed like code). This script reads them
and builds:

- one Unity Catalog metric view per grain table that has metrics (measures, dimensions, joins);
- a Genie Agent that sees only those metric views, plus your short text instructions.

Change a rule in the Markdown, run `apply` again, and every view and the agent follow.

Commands:
    python icm2mv.py check    <folder>                             # parse and validate only
    python icm2mv.py build    <folder> --target cat.schema         # write SQL + Genie JSON to ./out
    python icm2mv.py apply    <folder> --target cat.schema --warehouse <id> [--genie "Title"]
    python icm2mv.py validate <folder> --target cat.schema --warehouse <id>  # query every measure

The file format is described in README.md and shown in example/semantic/.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import time
import uuid
from dataclasses import dataclass, field
from pathlib import Path

import yaml

COL_RE = re.compile(r"\b([A-Za-z_]\w*)\.([A-Za-z_]\w*)\b")
IDENT_RE = re.compile(r"^[A-Za-z_]\w*$")


# ---------------------------------------------------------------- model


@dataclass
class Table:
    name: str
    grain: str
    keys: list[str]
    columns: list[str]


@dataclass
class Join:
    left: str
    right: str
    on: str


@dataclass
class Metric:
    name: str
    table: str
    sql: str
    definition: str
    synonyms: list[str]


@dataclass
class Dimension:
    name: str
    sql: str
    definition: str


@dataclass
class Semantic:
    source_schema: str
    tables: dict[str, Table]
    joins: list[Join]
    metrics: list[Metric]
    dimensions: list[Dimension]
    instructions: list[str]
    errors: list[str] = field(default_factory=list)


# ---------------------------------------------------------------- parsing


def md_tables(text: str) -> list[list[dict[str, str]]]:
    """Every pipe table in a Markdown text, as a list of {header: cell} rows."""
    out, rows = [], []
    for line in text.splitlines() + [""]:
        s = line.strip()
        if s.startswith("|") and s.endswith("|"):
            rows.append([c.strip() for c in s[1:-1].split("|")])
            continue
        if len(rows) >= 2:
            head, body = rows[0], [r for r in rows[2:]]
            out.append([dict(zip(head, r)) for r in body])
        rows = []
    return out


def table_with(text: str, *headers: str) -> list[dict[str, str]]:
    for t in md_tables(text):
        if t and all(h in t[0] for h in headers):
            return t
    return []


def unquote(cell: str) -> str:
    """Strip one pair of backticks around a cell, if any."""
    cell = cell.strip()
    if len(cell) >= 2 and cell[0] == "`" and cell[-1] == "`":
        return cell[1:-1].strip()
    return cell


def csv_cell(cell: str) -> list[str]:
    return [unquote(x) for x in cell.split(",") if x.strip()]


def read(folder: Path, name: str, required: bool = True) -> str:
    p = folder / name
    if not p.exists():
        if required:
            raise SystemExit(f"missing {p}")
        return ""
    return p.read_text(encoding="utf-8")


def parse(folder: Path) -> Semantic:
    sources, metrics_md = read(folder, "sources.md"), read(folder, "metrics.md")
    dims_md, instr_md = read(folder, "dimensions.md", False), read(folder, "instructions.md", False)

    m = re.search(r"Source schema:\s*`?([\w.]+)`?", sources)
    if not m:
        raise SystemExit("sources.md needs a line like: Source schema: `catalog.schema`")
    tables = {}
    for r in table_with(sources, "Table", "Grain", "Key"):
        name = unquote(r["Table"])
        tables[name] = Table(name, r["Grain"], csv_cell(r["Key"]), csv_cell(r.get("Columns", "")))
    joins = [Join(unquote(r["From"]), unquote(r["To"]), unquote(r["On"]))
             for r in table_with(sources, "From", "To", "On")]
    metrics = [Metric(r["Metric"].strip(), unquote(r["Table"]), unquote(r["SQL"]),
                      r.get("Definition", "").strip(), csv_cell(r.get("Synonyms", "")))
               for r in table_with(metrics_md, "Metric", "Table", "SQL")]
    dims = [Dimension(unquote(r["Dimension"]), unquote(r["SQL"]), r.get("Definition", "").strip())
            for r in table_with(dims_md, "Dimension", "SQL")]
    instructions = [ln.strip()[2:].strip() for ln in instr_md.splitlines()
                    if ln.strip().startswith(("- ", "* "))]
    sem = Semantic(m.group(1), tables, joins, metrics, dims, instructions)
    sem.errors = check(sem)
    return sem


def check(sem: Semantic) -> list[str]:
    """Plain-language problems a person can fix in the Markdown."""
    errs = []
    known = set(sem.tables)
    if not sem.tables:
        errs.append("sources.md: no table found (need columns Table | Grain | Key)")
    if not sem.metrics:
        errs.append("metrics.md: no metric found (need columns Metric | Table | SQL)")
    for j in sem.joins:
        for t in (j.left, j.right):
            if t not in known:
                errs.append(f"sources.md join {j.left} -> {j.right}: unknown table '{t}'")
        if not COL_RE.search(j.on):
            errs.append(f"sources.md join {j.left} -> {j.right}: write columns as table.column")
    names = set()
    for x in sem.metrics + sem.dimensions:
        kind = "metric" if isinstance(x, Metric) else "dimension"
        if x.name.lower() in names:
            errs.append(f"{kind} '{x.name}' is defined twice")
        names.add(x.name.lower())
        used = {t for t, _ in COL_RE.findall(x.sql)} & known | ({x.table} if kind == "metric" else set())
        if not used:
            errs.append(f"{kind} '{x.name}': no table.column found in its SQL")
        if kind == "metric" and x.table not in known:
            errs.append(f"metric '{x.name}': unknown table '{x.table}'")
        if kind == "dimension" and not IDENT_RE.match(x.name):
            errs.append(f"dimension '{x.name}': use letters, digits and _ only")
        if "`" in x.sql:
            errs.append(f"{kind} '{x.name}': stray backtick in SQL")
    for mt in sem.metrics:
        if mt.table in known:
            reach = set(join_paths(mt.table, sem.joins))
            missing = {t for t, _ in COL_RE.findall(mt.sql) if t in known} - reach
            if missing:
                errs.append(f"metric '{mt.name}': table {mt.table} cannot reach {sorted(missing)} "
                            "through the joins in sources.md")
    return errs


# ---------------------------------------------------------------- generation


def join_paths(root: str, joins: list[Join]) -> dict[str, str]:
    """table -> its path in a metric view rooted at root (first listed path wins)."""
    paths = {root: "source"}
    frontier = [root]
    while frontier:
        nxt = []
        for t in frontier:
            for j in joins:
                if j.left == t and j.right not in paths:
                    alias = f"dim_{j.right}"
                    paths[j.right] = alias if paths[t] == "source" else f"{paths[t]}.{alias}"
                    nxt.append(j.right)
        frontier = nxt
    return paths


def relocate(sql: str, paths: dict[str, str]) -> str:
    """table.column -> path.column, for tables in this view. Leaves other dotted names alone."""
    return COL_RE.sub(lambda m: f"{paths[m.group(1)]}.{m.group(2)}" if m.group(1) in paths
                      else m.group(0), sql)


def leaf(path: str) -> str:
    return path.rsplit(".", 1)[-1]


def yaml_joins(root: str, joins: list[Join], paths: dict[str, str], source_schema: str) -> list[dict]:
    def kids(table: str) -> list[dict]:
        out = []
        for j in joins:
            if j.left != table or j.right not in paths:
                continue
            alias = f"dim_{j.right}"
            if paths[j.right] != (alias if paths[table] == "source" else f"{paths[table]}.{alias}"):
                continue  # this table is reached by an earlier path
            # rewrite ON: left side to the parent alias, right side to this alias
            on = COL_RE.sub(lambda m: f"{'source' if m.group(1) == root else leaf(paths[m.group(1)])}"
                            f".{m.group(2)}" if m.group(1) in (j.left, j.right) else m.group(0), j.on)
            node = {"name": leaf(paths[j.right]), "source": f"{source_schema}.{j.right}", "on": on}
            sub = kids(j.right)
            if sub:
                node["joins"] = sub
            out.append(node)
        return out

    return kids(root)


def view_name(table: str, prefix: str) -> str:
    return f"{prefix}{table}_metrics"


def build(sem: Semantic, prefix: str = "") -> dict[str, dict]:
    """view name -> metric view spec (YAML 1.1 as a dict)."""
    views = {}
    by_table: dict[str, list[Metric]] = {}
    for mt in sem.metrics:
        by_table.setdefault(mt.table, []).append(mt)
    for root, metrics in by_table.items():
        paths = join_paths(root, sem.joins)
        dims = []
        for t, path in paths.items():
            tb = sem.tables[t]
            for c in tb.columns:
                dims.append({"name": c, "expr": f"{path}.{c}",
                             "comment": f"{t}.{c}. {tb.grain}."})
        for d in sem.dimensions:
            used = {t for t, _ in COL_RE.findall(d.sql) if t in sem.tables}
            if used and used <= set(paths):
                dims.append({"name": d.name, "expr": relocate(d.sql, paths), "comment": d.definition})
        seen = {}
        for d in dims:
            if d["name"].lower() in seen:
                raise SystemExit(f"view on {root}: two dimensions named '{d['name']}' "
                                 f"({seen[d['name'].lower()]} and {d['expr']}). Rename one.")
            seen[d["name"].lower()] = d["expr"]
        measures = []
        for mt in metrics:
            syn = list(dict.fromkeys([mt.name.lower()] + [s.lower() for s in mt.synonyms]))[:10]
            measures.append({"name": mt.name, "expr": relocate(mt.sql, paths),
                             "comment": mt.definition, "synonyms": syn})
        tb = sem.tables[root]
        spec = {"version": "1.1", "source": f"{sem.source_schema}.{root}",
                "comment": f"Metrics on {root}. Grain: {tb.grain}. Key: {', '.join(tb.keys)}. "
                           "Generated by icm2mv from Markdown rules in Git; edit those, not this view."}
        j = yaml_joins(root, sem.joins, paths, sem.source_schema)
        if j:
            spec["joins"] = j
        spec["dimensions"] = dims
        spec["measures"] = measures
        views[view_name(root, prefix)] = spec
    return views


def ddl(target: str, name: str, spec: dict) -> str:
    body = yaml.safe_dump(spec, sort_keys=False, width=1000, allow_unicode=True)
    return f"CREATE OR REPLACE VIEW {target}.{name}\nWITH METRICS\nLANGUAGE YAML\nAS $$\n{body}$$"


def genie_space(sem: Semantic, target: str, views: dict[str, dict]) -> dict:
    """Serialized Genie space: the metric views as its only data, plus one text instruction."""
    text = "\n".join(f"- {ln}" for ln in sem.instructions) or "- Use the metric views."
    instr = {"content": [text]}
    instr["id"] = uuid.uuid5(uuid.NAMESPACE_URL, json.dumps(instr, sort_keys=True)).hex
    return {
        "version": 2,
        "data_sources": {"tables": [{"identifier": f"{target}.{n}"} for n in sorted(views)]},
        "instructions": {"text_instructions": [instr]},
    }


def validate_sql(target: str, name: str, spec: dict) -> str:
    cols = ", ".join(f"MEASURE(`{m['name']}`) AS `{m['name']}`" for m in spec["measures"])
    return f"SELECT {cols} FROM {target}.{name}"


# ---------------------------------------------------------------- Databricks


def workspace():
    try:
        from databricks.sdk import WorkspaceClient
    except ImportError:
        raise SystemExit("pip install databricks-sdk  (needed for apply and validate)")
    return WorkspaceClient()


def run_sql(w, warehouse: str, sql: str):
    from databricks.sdk.service.sql import StatementState
    r = w.statement_execution.execute_statement(statement=sql, warehouse_id=warehouse, wait_timeout="50s")
    while r.status.state in (StatementState.PENDING, StatementState.RUNNING):
        time.sleep(1)
        r = w.statement_execution.get_statement(r.statement_id)
    if r.status.state != StatementState.SUCCEEDED:
        raise RuntimeError(f"{r.status.error.message if r.status.error else r.status.state}")
    return r


def upsert_space(w, warehouse: str, title: str, space: dict, parent: str | None) -> str:
    serialized = json.dumps(space)
    token = None
    while True:
        resp = w.genie.list_spaces(page_token=token)
        for s in resp.spaces or []:
            if s.title == title:
                w.genie.update_space(s.space_id, serialized_space=serialized, title=title,
                                     warehouse_id=warehouse)
                return s.space_id
        token = resp.next_page_token
        if not token:
            break
    kw = {"title": title}
    if parent:
        w.workspace.mkdirs(parent)
        kw["parent_path"] = parent
    return w.genie.create_space(warehouse, serialized, **kw).space_id


# ---------------------------------------------------------------- CLI


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="icm2mv", description=__doc__.split("\n\n")[0])
    ap.add_argument("command", choices=["check", "build", "apply", "validate"])
    ap.add_argument("folder", type=Path, help="folder with sources.md, metrics.md, ...")
    ap.add_argument("--target", help="catalog.schema where the metric views go")
    ap.add_argument("--prefix", default="", help="name prefix for the views, e.g. sales_")
    ap.add_argument("--warehouse", help="SQL warehouse id (apply, validate)")
    ap.add_argument("--genie", metavar="TITLE", help="also create or update a Genie Agent")
    ap.add_argument("--parent", help="workspace folder for a new Genie Agent")
    ap.add_argument("--out", type=Path, default=Path("out"), help="where build writes files")
    a = ap.parse_args(argv)

    sem = parse(a.folder)
    if sem.errors:
        print("Problems in the rule files:")
        for e in sem.errors:
            print("  -", e)
        return 1
    views = build(sem, a.prefix)
    print(f"OK: {len(sem.metrics)} metrics, {len(sem.dimensions)} dimensions, "
          f"{len(sem.instructions)} instructions -> {len(views)} metric views")
    if a.command == "check":
        return 0
    if not a.target or a.target.count(".") != 1:
        ap.error("--target catalog.schema is required")

    if a.command == "build":
        a.out.mkdir(parents=True, exist_ok=True)
        for n, spec in views.items():
            (a.out / f"{n}.sql").write_text(ddl(a.target, n, spec) + "\n", encoding="utf-8")
        (a.out / "genie_space.json").write_text(
            json.dumps(genie_space(sem, a.target, views), indent=2) + "\n", encoding="utf-8")
        print(f"wrote {len(views)} .sql files and genie_space.json to {a.out}/")
        return 0

    if not a.warehouse:
        ap.error("--warehouse is required for apply and validate")
    w = workspace()
    if a.command == "apply":
        for n, spec in views.items():
            run_sql(w, a.warehouse, ddl(a.target, n, spec))
            print(f"created metric view {a.target}.{n}")
        if a.genie:
            sid = upsert_space(w, a.warehouse, a.genie, genie_space(sem, a.target, views), a.parent)
            print(f"Genie Agent '{a.genie}': {sid}")
    for n, spec in views.items():  # apply also validates
        r = run_sql(w, a.warehouse, validate_sql(a.target, n, spec))
        row = (r.result.data_array or [[]])[0] if r.result else []
        print(f"{n}: " + ", ".join(f"{m['name']}={v}" for m, v in zip(spec["measures"], row)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
