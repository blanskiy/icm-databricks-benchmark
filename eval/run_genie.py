"""Run a Genie Agent arm over the question set, graded the same way as the code-agent arms.

    python -m eval.run_genie --arm g1|g2 --split dev|test [--ids dev-01,dev-03] [--repeats 1]

Asks the Genie space each question through the conversation API, takes the SQL
Genie wrote, runs it with the same Env.run_sql the code arms use, and grades it
with eval.grade.same_result. Writes results/raw/<run>.jsonl in the run_arms
format and logs the same MLflow metrics. Genie doesn't report tokens, so the
token fields are null and excluded from the averages.
"""

import argparse
import json
import time
from datetime import datetime, timezone

import mlflow

from agents.common import ROOT, Env
from eval.grade import same_result
from eval.run_arms import load
from settings import experiment

ARMS = {"g1": "g1_hand_built", "g2": "g2_icm_built", "g3": "g3_metric_views"}


@mlflow.trace(span_type="AGENT")
def ask_genie(w, space_id, question):
    """One Genie conversation. Returns (sql, genie_text, error)."""
    for attempt in range(3):
        try:
            msg = w.genie.start_conversation_and_wait(space_id, question)
            break
        except Exception as exc:  # Genie rate limits / transient errors: back off and retry
            if attempt == 2:
                return None, None, repr(exc)[:500]
            time.sleep(15 * (attempt + 1))
    sql, text = None, []
    for att in msg.attachments or []:
        if att.query and att.query.query:
            sql = att.query.query
        if att.text and att.text.content:
            text.append(att.text.content)
    status = getattr(msg.status, "value", str(msg.status))
    error = None if sql else f"no SQL from Genie (status {status})"
    return sql, " ".join(text)[:300] or None, error


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--arm", required=True, choices=ARMS)
    ap.add_argument("--split", default="dev")
    ap.add_argument("--ids", default="")
    ap.add_argument("--repeats", type=int, default=1)
    ap.add_argument("--data", default=None, help="folder with questions.jsonl + gold_results.jsonl")
    ap.add_argument("--tag", default="", help="extra run-name tag, e.g. h5c1")
    args = ap.parse_args()

    spaces = json.loads((ROOT / "genie" / "spaces.json").read_text())
    space = spaces[ARMS[args.arm]]
    mlflow.set_tracking_uri("databricks")
    mlflow.set_experiment(experiment())
    env = Env(endpoint=None)  # only its warehouse client is used
    qs, gold = load(args.split, set(filter(None, args.ids.split(","))), args.data)

    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S")
    run_name = f"{args.arm}-{args.split}{'-' + args.tag if args.tag else ''}-genie-{stamp}"
    out_path = ROOT / "results" / "raw" / f"{run_name}.jsonl"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    rows = []
    with mlflow.start_run(run_name=run_name), out_path.open("w", encoding="utf-8") as out:
        mlflow.log_params({"arm": args.arm, "split": args.split, "endpoint": "genie",
                           "space_id": space["space_id"], "repeats": args.repeats})
        for rep in range(1, args.repeats + 1):
            for q in qs:
                start = time.time()
                sql, text, error = ask_genie(env.w, space["space_id"], q["question"])
                secs = round(time.time() - start, 2)
                trace_id = mlflow.get_last_active_trace_id()
                got = env.run_sql(sql, max_rows=10000) if sql else {"error": error}
                correct = "rows" in got and same_result(got["rows"], gold[q["id"]]["rows"])
                row = {"id": q["id"], "repeat": rep, "arm": args.arm, "endpoint": "genie",
                       "correct": correct, "seconds": secs, "sql": sql, "answer": text,
                       "error": error or got.get("error"), "calls": 1,
                       "prompt_tokens": None, "completion_tokens": None, "sql_runs": None,
                       "notes": [], "trace_id": trace_id}
                rows.append(row)
                out.write(json.dumps(row) + "\n")
                print(f"{q['id']} r{rep} {'OK ' if correct else 'BAD'} {secs:>6}s")
        n = len(rows) or 1
        summary = {"accuracy": sum(r["correct"] for r in rows) / n,
                   "avg_seconds": sum(r["seconds"] for r in rows) / n,
                   "avg_calls": 1.0}
        mlflow.log_metrics(summary)
        mlflow.log_artifact(str(out_path))
    print(json.dumps({"run": run_name, **summary}, indent=2))


if __name__ == "__main__":
    main()
