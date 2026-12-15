"""Addendum B: build the 6 GOV Genie spaces.

ICM-built ("GOV ICM <agent>"): walk company > domain > agent in addendum/governance/icm/ and
generate each space with the G2 generator's parsers (measures, filters, expressions, joins,
one short instruction). One command rebuilds all three agents from the files.

Hand-built ("GOV hand <agent>"): one instruction block per space holding the text in
addendum/governance/hand/<agent>.md, a team's pasted copy of the rules that agent needs.
Those copies are kept by hand; this script only uploads them (the UI paste step).

    python addendum/governance/build_spaces.py icm      # rebuild the 3 ICM-built spaces
    python addendum/governance/build_spaces.py hand     # upload the 3 hand copies
    python addendum/governance/build_spaces.py init-hand  # one-time: write the hand copies
"""

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT / "genie"))
sys.path.insert(0, str(ROOT / "genie" / "icm_built"))
from build import (  # noqa: E402
    parse_metrics,
    parse_rules,
    parse_schema,
    parse_time,
    translate_metrics,
)
from common import CATALOG_SCHEMA, create_or_update, export_space, newid, sort_ids  # noqa: E402

ICM = HERE / "icm"
HAND = HERE / "hand"
SPACES = HERE / "spaces.json"
AGENTS = ["finance-revenue", "sales-regions", "sales-accounts"]


def agent_meta(agent):
    """Purpose, inherited folders and tables from the agent's AGENTS.md."""
    md = (ICM / "agents" / agent / "AGENTS.md").read_text(encoding="utf-8")
    field = lambda k: re.search(rf"\*\*{k}:\*\*\s*(.+)", md).group(1).strip()
    inherits = [p.strip().rstrip("/") for p in field("Inherits").split(",")]
    tables = [t.strip() for t in field("Tables").split(",")]
    return {"purpose": field("Purpose"), "inherits": inherits, "tables": tables}


def layered(agent, name):
    """The file `name` from each inherited folder, top-down; missing ones skipped."""
    parts = []
    for folder in agent_meta(agent)["inherits"]:
        p = ICM / folder / name
        if p.exists():
            parts.append(p.read_text(encoding="utf-8"))
    return parts


def icm_space(agent):
    meta = agent_meta(agent)
    metric_rows = [row for md in layered(agent, "metrics.md") for row in parse_metrics(md)]
    measures, m_filters, fallbacks = translate_metrics(metric_rows)
    t_expr, t_lines = [], []
    for md in layered(agent, "metrics.md"):
        e, l = parse_time(md)
        t_expr += e
        t_lines += l
    r_filters, r_expr, r_lines = [], [], []
    for md in layered(agent, "rules.md"):
        f, e, l = parse_rules(md)
        r_filters += f
        r_expr += e
        r_lines += [x for x in l if not x.startswith("OWNERS")]
    desc, joins = parse_schema("\n".join(layered(agent, "schema.md")))
    tables = set(meta["tables"])
    joins = [j for j in joins if j["left"]["alias"] in tables and j["right"]["alias"] in tables]

    lines = [f"Purpose: {meta['purpose']}"] + r_lines + t_lines
    for name, definition, sql_text in fallbacks:
        lines.append(f"{name}: {definition}. SQL: {sql_text.replace('`', '')}")
    lines.append("When a question names a metric, use the SQL measure with that name or synonym, "
                 "and the matching filters and expressions; never recompute a metric from raw columns.")
    return {
        "version": 2,
        "data_sources": {"tables": [{"identifier": f"{CATALOG_SCHEMA}.{t}", "description": [desc[t]]}
                                    for t in sorted(tables) if t in desc]},
        "instructions": {
            "text_instructions": [{"id": newid(), "content": ["\n".join(f"- {l}" for l in lines)]}],
            "join_specs": sort_ids(joins),
            "sql_snippets": {"measures": sort_ids(measures), "filters": sort_ids(m_filters + r_filters),
                             "expressions": sort_ids(t_expr + r_expr)},
        },
    }, fallbacks


def hand_space(agent):
    meta = agent_meta(agent)
    text = (HAND / f"{agent}.md").read_text(encoding="utf-8")
    return {"version": 2,
            "data_sources": {"tables": [{"identifier": f"{CATALOG_SCHEMA}.{t}"} for t in sorted(meta["tables"])]},
            "instructions": {"text_instructions": [{"id": newid(), "content": [text]}]}}


def init_hand():
    """One-time: the copy a team would paste, from the files as they are today.
    After this the hand copies live on their own, as pasted text does."""
    HAND.mkdir(exist_ok=True)
    for agent in AGENTS:
        meta = agent_meta(agent)
        body = []
        for name in ("metrics.md", "rules.md", "schema.md"):
            for md in layered(agent, name):
                body.append("\n".join(ln for ln in md.strip().splitlines() if not ln.startswith("OWNERS")).strip())
        text = f"# {agent}\n\nPurpose: {meta['purpose']}\n\n" + "\n\n".join(body) + "\n"
        (HAND / f"{agent}.md").write_text(re.sub(r"\n{3,}", "\n\n", text), encoding="utf-8")
        print("wrote", HAND / f"{agent}.md")


def record(key, title, space_id):
    data = json.loads(SPACES.read_text()) if SPACES.exists() else {}
    data[key] = {"title": title, "space_id": space_id}
    SPACES.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def main(mode):
    if mode == "init-hand":
        return init_hand()
    out = HERE / "exported"
    out.mkdir(exist_ok=True)
    for agent in AGENTS:
        if mode == "icm":
            space, fallbacks = icm_space(agent)
            if fallbacks:
                print(agent, "fell back to instructions:", [f[0] for f in fallbacks])
            title = f"GOV ICM {agent}"
        else:
            space, title = hand_space(agent), f"GOV hand {agent}"
        if "--dry-run" in sys.argv:
            print(json.dumps(space, indent=2))
            continue
        sid = create_or_update(title, f"Addendum B governance test: {title}", space)
        export_space(sid, out / f"{mode}-{agent}.json")
        record(f"{mode}-{agent}", title, sid)


if __name__ == "__main__":
    main(sys.argv[1])
