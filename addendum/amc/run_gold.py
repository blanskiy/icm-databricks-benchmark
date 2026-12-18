"""Addendum D (AMC): run every gold and stale SQL once and save the result sets.

    python -m addendum.amc.run_gold

Writes addendum/amc/data/gold_results.jsonl: id, rows, and stale = {label: rows} for each stale
variant whose result differs from the gold (a variant with the same result cannot be told apart).
"""

import json

from addendum.amc.questions import DATA
from eval.grade import same_result
from eval.run_gold import run
from settings import warehouse_id


def main():
    from databricks.sdk import WorkspaceClient
    w, wid = WorkspaceClient(), warehouse_id()
    qs = [json.loads(x) for x in (DATA / "questions.jsonl").read_text().splitlines()]
    cache, out, bad = {}, [], 0

    def rows(sql):
        if sql not in cache:
            res = run(w, wid, sql)
            if "error" in res:
                raise SystemExit(f"Gold SQL failed: {res['error']}\n{sql}")
            cache[sql] = res["rows"]
        return cache[sql]

    for q in qs:
        gold = rows(q["gold_sql"])
        stale = {}
        for label, sql in q["stale_sql"].items():
            r = rows(sql)
            if not same_result(r, gold):
                stale[label] = r
        if not gold:
            bad += 1
        out.append({"id": q["id"], "rows": gold, "stale": stale})
        print(f"{q['id']} gold={gold[:2]} stale_variants={len(stale)}")
    (DATA / "gold_results.jsonl").write_text("\n".join(json.dumps(o) for o in out) + "\n",
                                             encoding="utf-8")
    print(f"{len(out)} questions, {len(cache)} distinct queries, {bad} with empty gold")


if __name__ == "__main__":
    main()
