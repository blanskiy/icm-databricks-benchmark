"""Run a scale-addendum arm on a split, graded like the locked runs.

python -m addendum.scale.run_scale --arm mono_scale|rag_scale|icm_scale --split dev|test
       [--ids ...] [--repeats N] [--cache] [--budget 20]

Writes results/raw/scale-{arm}-{split}-{stamp}.jsonl with the run_arms fields plus
cached_tokens and cache_write_tokens. --budget stops the run once the addendum's total
Claude spend (all scale-* raw files, list price incl. cache prices) reaches it.
"""

import argparse
import glob
import json
import time
from datetime import datetime, timezone

import mlflow

import settings
from addendum.scale import agents as S
from agents.common import ROOT, Env
from eval.grade import same_result
from eval.run_arms import load
from settings import experiment

# Claude Sonnet 5.5 list prices, $ per million tokens.
P_IN, P_OUT, P_CACHE_READ, P_CACHE_WRITE = 2.00, 10.00, 0.10, 2.50


def row_cost(r):
    """Billed cost. prompt_tokens counts every input token; cached and written tokens are
    priced at their own rates instead of the input rate."""
    pt, ct = r.get("prompt_tokens") or 0, r.get("completion_tokens") or 0
    cr, cw = r.get("cached_tokens") or 0, r.get("cache_write_tokens") or 0
    plain = max(0, pt - cr - cw)
    return (plain * P_IN + cr * P_CACHE_READ + cw * P_CACHE_WRITE + ct * P_OUT) / 1e6


def spent():
    total = 0.0
    for f in glob.glob(str(ROOT / "results" / "raw" / "scale-*.jsonl")):
        total += sum(row_cost(json.loads(line)) for line in open(f, encoding="utf-8") if line.strip())
    return total


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--arm", required=True, choices=list(S.ARMS))
    ap.add_argument("--split", default="dev")
    ap.add_argument("--ids", default="")
    ap.add_argument("--repeats", type=int, default=1)
    ap.add_argument("--cache", action="store_true", help="cache_control on mono_scale's system block")
    ap.add_argument("--budget", type=float, default=20.0)
    a = ap.parse_args()
    S.CACHE["on"] = a.cache

    mlflow.set_tracking_uri("databricks")
    mlflow.set_experiment(experiment())
    mlflow.openai.autolog()
    env = Env(settings.claude_endpoint())
    qs, gold = load(a.split, set(filter(None, a.ids.split(","))))
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S")
    name = f"scale-{a.arm}{'-cache' if a.cache else ''}-{a.split}-{stamp}"
    out_path = ROOT / "results" / "raw" / f"{name}.jsonl"
    if a.arm == "rag_scale":  # build the embedding index before the clock starts
        t0 = time.time()
        S._INDEX[env.endpoint] = S.Index(env)
        print(f"rag index: {len(S._INDEX[env.endpoint].chunks)} chunks in {time.time() - t0:.0f}s")
    rows, stopped = [], False
    with mlflow.start_run(run_name=name), out_path.open("w", encoding="utf-8") as out:
        mlflow.log_params({"arm": a.arm, "split": a.split, "cache": a.cache, "repeats": a.repeats,
                           "addendum": "A_context_scale"})
        for rep in range(1, a.repeats + 1):
            for q in qs:
                if spent() >= a.budget:
                    print(f"BUDGET STOP at ${spent():.2f}")
                    stopped = True
                    break
                start = time.time()
                try:
                    final, usage = S.ARMS[a.arm](env, q["question"])
                    error = None
                except Exception as exc:
                    final, usage, error = {"sql": None}, None, repr(exc)[:500]
                secs = round(time.time() - start, 2)
                got = env.run_sql(final["sql"], max_rows=10000) if final.get("sql") else {"error": "no sql"}
                correct = "rows" in got and same_result(got["rows"], gold[q["id"]]["rows"])
                row = {"id": q["id"], "repeat": rep, "arm": a.arm, "cache": a.cache, "endpoint": settings.claude_endpoint(),
                       "correct": correct, "seconds": secs, "sql": final.get("sql"),
                       "answer": final.get("answer"), "error": error or got.get("error"),
                       "calls": usage.calls if usage else 0,
                       "prompt_tokens": usage.prompt_tokens if usage else 0,
                       "completion_tokens": usage.completion_tokens if usage else 0,
                       "cached_tokens": usage.cached_tokens if usage else 0,
                       "cache_write_tokens": usage.cache_write_tokens if usage else 0,
                       "notes": usage.notes if usage else [], "trace_id": mlflow.get_last_active_trace_id()}
                row["usd"] = round(row_cost(row), 5)
                rows.append(row)
                out.write(json.dumps(row) + "\n")
                out.flush()
                print(f"{q['id']} r{rep} {'OK ' if correct else 'BAD'} {secs:6}s calls={row['calls']} "
                      f"tok={row['prompt_tokens']}+{row['completion_tokens']} cached={row['cached_tokens']} "
                      f"write={row['cache_write_tokens']} ${row['usd']:.4f} {row['notes']}")
            if stopped:
                break
        n = len(rows) or 1
        summary = {"run": name, "accuracy": sum(r["correct"] for r in rows) / n,
                   "avg_seconds": sum(r["seconds"] for r in rows) / n,
                   "avg_prompt_tokens": sum(r["prompt_tokens"] for r in rows) / n,
                   "avg_cached_tokens": sum(r["cached_tokens"] for r in rows) / n,
                   "avg_completion_tokens": sum(r["completion_tokens"] for r in rows) / n,
                   "usd": sum(r["usd"] for r in rows), "addendum_total_usd": spent(), "stopped": stopped}
        mlflow.log_metrics({k: v for k, v in summary.items() if isinstance(v, (int, float))})
        print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
