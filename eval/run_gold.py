"""Run every gold query on a SQL warehouse and save the answers.

Usage: python eval/run_gold.py --warehouse <id>
Writes eval/datasets/gold_results.jsonl: id, columns, rows, row_count, seconds, error.
"""

import argparse
import json
import time
from pathlib import Path

from databricks.sdk import WorkspaceClient
from databricks.sdk.service.sql import StatementState

HERE = Path(__file__).parent / "datasets"


def run(w, warehouse, sql):
    start = time.time()
    r = w.statement_execution.execute_statement(
        statement=sql, warehouse_id=warehouse, wait_timeout="50s")
    while r.status.state in (StatementState.PENDING, StatementState.RUNNING):
        time.sleep(2)
        r = w.statement_execution.get_statement(r.statement_id)
    secs = round(time.time() - start, 2)
    if r.status.state != StatementState.SUCCEEDED:
        return {"error": str(r.status.error), "seconds": secs}
    cols = [c.name for c in r.manifest.schema.columns]
    rows = (r.result.data_array or []) if r.result else []
    return {"columns": cols, "rows": rows, "row_count": len(rows), "seconds": secs}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--warehouse", required=True)
    ap.add_argument("--questions", default=str(HERE / "questions.jsonl"))
    ap.add_argument("--out", default=str(HERE / "gold_results.jsonl"))
    args = ap.parse_args()
    w = WorkspaceClient()
    qs = [json.loads(line) for line in Path(args.questions).read_text().splitlines()]
    out = []
    for q in qs:
        res = run(w, args.warehouse, q["gold_sql"])
        out.append({"id": q["id"], **res})
        print(q["id"], res.get("row_count"), res.get("seconds"), res.get("error", ""))
    Path(args.out).write_text(
        "\n".join(json.dumps(o) for o in out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
