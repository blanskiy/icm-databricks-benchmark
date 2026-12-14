"""Addendum B: ask the 6 GOV spaces the shared-metric questions and grade them.

    python addendum/governance/evaluate.py consistency          # (c) before any change, FY offset 11
    python addendum/governance/evaluate.py fy --fy-offset 10    # (b) after the 1 March change

Gold is computed here from the rule (fiscal year = YEAR(ADD_MONTHS(l_shipdate, offset))).
Writes results/raw/gov-<phase>-<stamp>.jsonl and prints one line per answer.
"""

import argparse
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT))
from agents.common import Env  # noqa: E402
from eval.grade import same_result  # noqa: E402
from eval.run_genie import ask_genie  # noqa: E402

NET = "ROUND(SUM(CASE WHEN l_returnflag <> 'R' THEN l_extendedprice * (1 - l_discount) END), 2)"
ALL = ["finance-revenue", "sales-regions", "sales-accounts"]
SALES = ["sales-regions", "sales-accounts"]


def questions(phase, k):
    fy = lambda y: f"YEAR(ADD_MONTHS(l_shipdate, {k})) = {y}"
    if phase == "consistency":
        return [
            ("C1", "What was net revenue in fiscal year 1995?", ALL,
             f"SELECT {NET} FROM samples.tpch.lineitem WHERE {fy(1995)}"),
            ("C2", "What was net revenue in fiscal year 1997?", ALL,
             f"SELECT {NET} FROM samples.tpch.lineitem WHERE {fy(1997)}"),
            ("C3", "How many orders were there in fiscal year 1996?", ALL,
             f"SELECT COUNT(DISTINCT l_orderkey) FROM samples.tpch.lineitem WHERE {fy(1996)}"),
            ("C4", "What was FY1995 net revenue for EMEA customers?", SALES,
             f"SELECT {NET} FROM samples.tpch.lineitem JOIN samples.tpch.orders ON l_orderkey = o_orderkey "
             "JOIN samples.tpch.customer ON o_custkey = c_custkey JOIN samples.tpch.nation ON c_nationkey = n_nationkey "
             "JOIN samples.tpch.region ON n_regionkey = r_regionkey "
             f"WHERE r_name IN ('EUROPE', 'MIDDLE EAST', 'AFRICA') AND {fy(1995)}"),
        ]
    return [
        ("F1", "What was net revenue in fiscal year 1995?", ALL,
         f"SELECT {NET} FROM samples.tpch.lineitem WHERE {fy(1995)}"),
        ("F2", "What was gross revenue in fiscal year 1996?", ALL,
         f"SELECT ROUND(SUM(l_extendedprice), 2) FROM samples.tpch.lineitem WHERE {fy(1996)}"),
        ("F3", "How many orders were there in fiscal year 1997?", ALL,
         f"SELECT COUNT(DISTINCT l_orderkey) FROM samples.tpch.lineitem WHERE {fy(1997)}"),
    ]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("phase", choices=["consistency", "fy"])
    ap.add_argument("--fy-offset", type=int, default=11)
    a = ap.parse_args()
    spaces = json.loads((HERE / "spaces.json").read_text())
    env = Env(endpoint=None)
    qs = questions(a.phase, a.fy_offset)
    gold = {qid: env.run_sql(sql)["rows"] for qid, _, _, sql in qs}
    jobs = [(qid, q, approach, agent) for qid, q, agents, _ in qs for agent in agents for approach in ("icm", "hand")]

    def run(job):
        qid, q, approach, agent = job
        sql, text, err = ask_genie(env.w, spaces[f"{approach}-{agent}"]["space_id"], q)
        got = env.run_sql(sql, max_rows=10000) if sql else {"error": err}
        rows = got.get("rows")
        return {"phase": a.phase, "fy_offset": a.fy_offset, "id": qid, "question": q, "approach": approach,
                "agent": agent, "correct": rows is not None and same_result(rows, gold[qid]),
                "value": rows[0] if rows else None, "gold": gold[qid][0], "sql": sql, "error": err or got.get("error")}

    with ThreadPoolExecutor(3) as pool:
        rows = list(pool.map(run, jobs))
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S")
    out = ROOT / "results" / "raw" / f"gov-{a.phase}-{stamp}.jsonl"
    out.write_text("".join(json.dumps(r) + "\n" for r in rows), encoding="utf-8")
    for r in rows:
        print(f"{r['id']} {r['approach']:4} {r['agent']:16} {'OK ' if r['correct'] else 'BAD'} "
              f"got={r['value']} gold={r['gold']} {r['error'] or ''}")
    print("file:", out.name)


if __name__ == "__main__":
    main()
