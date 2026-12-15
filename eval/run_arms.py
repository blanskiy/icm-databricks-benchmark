"""Run code-agent arms over the question set, grade by executing each final SQL.

    python eval/run_arms.py --arm mono|rag|icm --split dev|test [--ids dev-01,dev-03]
                            [--repeats 1] [--endpoint <your Claude endpoint>]
                            [--temperature 0]

Writes results/raw/<run>.jsonl (one line per answer) and prints accuracy, tokens and latency.
"""

import argparse
import json
import time
from datetime import datetime, timezone
from pathlib import Path

import mlflow

import settings
from agents.baseline_mono import agent as mono
from agents.baseline_rag import agent as rag
from agents.common import ROOT, Env
from agents.icm_staged import agent as icm
from eval.grade import same_result
from settings import experiment

ARMS = {"mono": mono, "rag": rag, "icm": icm}


def load(split, ids, data=None):
    """data: a folder with questions.jsonl and gold_results.jsonl (default: the locked set)."""
    data = Path(data) if data else ROOT / "eval" / "datasets"
    qs = [json.loads(x) for x in (data / "questions.jsonl").read_text().splitlines()]
    gold = {g["id"]: g for g in map(json.loads, (data / "gold_results.jsonl").read_text().splitlines())}
    qs = [q for q in qs if q["split"] == split and (not ids or q["id"] in ids)]
    return qs, gold


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--arm", required=True, choices=ARMS)
    ap.add_argument("--split", default="dev")
    ap.add_argument("--ids", default="")
    ap.add_argument("--repeats", type=int, default=1)
    ap.add_argument("--endpoint", default=None, help="default: settings.claude_endpoint()")
    ap.add_argument("--temperature", type=float, default=None)
    ap.add_argument("--data", default=None, help="folder with questions.jsonl + gold_results.jsonl")
    ap.add_argument("--tag", default="", help="extra run-name tag, e.g. h5c1")
    args = ap.parse_args()
    args.endpoint = args.endpoint or settings.claude_endpoint()

    mlflow.set_tracking_uri("databricks")
    mlflow.set_experiment(experiment())
    mlflow.openai.autolog()
    env = Env(args.endpoint, args.temperature)
    qs, gold = load(args.split, set(filter(None, args.ids.split(","))), args.data)

    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S")
    run_name = f"{args.arm}-{args.split}{'-' + args.tag if args.tag else ''}-{args.endpoint.split('_')[-1]}-{stamp}"
    out_path = ROOT / "results" / "raw" / f"{run_name}.jsonl"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    rows = []
    with mlflow.start_run(run_name=run_name), out_path.open("w", encoding="utf-8") as out:
        mlflow.log_params({"arm": args.arm, "split": args.split, "endpoint": args.endpoint,
                           "repeats": args.repeats, "temperature": args.temperature})
        for rep in range(1, args.repeats + 1):
            for q in qs:
                start = time.time()
                try:
                    final, usage = ARMS[args.arm].answer(env, q["question"])
                    error = None
                except Exception as exc:  # keep going; a crash counts as wrong
                    final, usage, error = {"sql": None}, None, repr(exc)[:500]
                secs = round(time.time() - start, 2)
                trace_id = mlflow.get_last_active_trace_id()
                got = env.run_sql(final["sql"], max_rows=10000) if final.get("sql") else {"error": "no sql"}
                correct = "rows" in got and same_result(got["rows"], gold[q["id"]]["rows"])
                row = {"id": q["id"], "repeat": rep, "arm": args.arm, "endpoint": args.endpoint,
                       "correct": correct, "seconds": secs, "sql": final.get("sql"),
                       "answer": final.get("answer"), "error": error or got.get("error"),
                       "calls": usage.calls if usage else 0,
                       "prompt_tokens": usage.prompt_tokens if usage else 0,
                       "completion_tokens": usage.completion_tokens if usage else 0,
                       "sql_runs": usage.sql_runs if usage else 0,
                       "notes": usage.notes if usage else [], "trace_id": trace_id}
                rows.append(row)
                out.write(json.dumps(row) + "\n")
                print(f"{q['id']} r{rep} {'OK ' if correct else 'BAD'} {secs:>6}s "
                      f"calls={row['calls']} tok={row['prompt_tokens']}+{row['completion_tokens']}")
        n = len(rows) or 1
        summary = {"accuracy": sum(r["correct"] for r in rows) / n,
                   "avg_seconds": sum(r["seconds"] for r in rows) / n,
                   "avg_prompt_tokens": sum(r["prompt_tokens"] for r in rows) / n,
                   "avg_completion_tokens": sum(r["completion_tokens"] for r in rows) / n,
                   "avg_calls": sum(r["calls"] for r in rows) / n}
        mlflow.log_metrics(summary)
        mlflow.log_artifact(str(out_path))
    print(json.dumps({"run": run_name, **summary}, indent=2))


if __name__ == "__main__":
    main()
