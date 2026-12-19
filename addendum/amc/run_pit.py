"""Addendum D (AMC), point-in-time test: answer the 20 past-date questions and grade them.

Arms (memory after the last note, see pit_memory.py): full, summary, summary_history,
amc_ledger, amc_history. Same model, prompt caching, retry rule and grading as run_amc.py.
The system prompt adds one line for every arm: when a question names a past date, use the
rules in force on that date.

A wrong answer is graded "current" if it matches today's rules (for the whole question or one
rule), or "other_date" if it matches the rules of another period.

    [AMC_SCENARIO=stress] python -m addendum.amc.run_pit --arm amc_history [--repeats 2] [--budget 15]
"""

import argparse
import glob
import json
import time
from datetime import datetime, timezone
from pathlib import Path

import mlflow

import settings
from addendum.amc.memory import MEM
from addendum.amc.pit_questions import FILE
from addendum.amc.run_amc import FINAL, HEADER, MAX_TOKENS, memory_text
from addendum.amc.timeline import N_NOTES, SCENARIO
from addendum.scale.agents import ScaleUsage
from addendum.scale.run_scale import row_cost
from agents.common import Env, parse_final, ref, text_of
from eval.grade import same_result
from settings import experiment

HERE = Path(__file__).resolve().parent
RAW = HERE / "results" / "raw"
ARMS = ["full", "summary", "summary_history", "amc_ledger", "amc_history"]
PIT_LINE = ("When a question names a past date, use the rules that were in force on that date. "
            "A rule changes on the date of the note that decided it.\n\n")


def context(arm):
    mem = memory_text("full", N_NOTES) if arm == "full" else \
        (MEM / "contexts" / f"pit_{arm}.md").read_text(encoding="utf-8")
    return (HEADER + PIT_LINE + "# reference/metrics.md\n" + ref("metrics.md")
            + "\n\n# reference/rules.md\n" + ref("rules.md")
            + "\n\n# reference/schema.md\n" + ref("schema.md") + "\n\n" + mem)


def answer(env, ctx, question):
    usage = ScaleUsage()
    system = [{"type": "text", "text": ctx, "cache_control": {"type": "ephemeral"}},
              {"type": "text", "text": FINAL}]
    messages = [{"role": "system", "content": system}, {"role": "user", "content": question}]

    def call():
        resp = env.client.chat.completions.create(model=env.endpoint, messages=messages,
                                                  max_tokens=MAX_TOKENS)
        usage.add(resp)
        return text_of(resp.choices[0].message.content)

    text = call()
    final = parse_final(text)
    got = env.run_sql(final["sql"], max_rows=10000) if final.get("sql") else {"error": "no sql"}
    if "error" in got:
        usage.notes.append("retry")
        messages += [{"role": "assistant", "content": text or "(empty)"},
                     {"role": "user", "content": f"That failed: {str(got['error'])[:800]}\n{FINAL}"}]
        text = call()
        final = parse_final(text)
        got = env.run_sql(final["sql"], max_rows=10000) if final.get("sql") else {"error": "no sql"}
    return final, got, usage


def spent():
    """Claude spend of the point-in-time test only: answers plus the summary_history build."""
    total = 0.0
    for f in glob.glob(str(RAW / "amc-pit-*.jsonl")) + glob.glob(str(RAW / "amc-stress-pit-*.jsonl")):
        total += sum(json.loads(x).get("usd", 0) for x in open(f, encoding="utf-8") if x.strip())
    for f in glob.glob(str(HERE / "memory*" / "pit_build_log.jsonl")):
        total += sum(row_cost(json.loads(x)) for x in open(f, encoding="utf-8") if x.strip())
    return total


def grade(got, g):
    correct = "rows" in got and same_result(got["rows"], g["rows"])
    hits = [] if correct or "rows" not in got else \
        [lbl for lbl, r in g["stale"].items() if same_result(got["rows"], r)]
    kind = "ok" if correct else \
        "current" if any(h.startswith("current") for h in hits) else \
        "other_date" if hits else "wrong"
    return correct, hits, kind


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--arm", required=True, choices=ARMS)
    ap.add_argument("--ids", default="", help="question ids, e.g. pit-q02-2026-01-12")
    ap.add_argument("--repeats", type=int, default=2)
    ap.add_argument("--budget", type=float, default=15.0, help="stop when this test's spend hits this")
    a = ap.parse_args()
    ids = set(filter(None, a.ids.split(",")))
    qs = [json.loads(x) for x in FILE.read_text().splitlines()]
    qs = [q for q in qs if not ids or q["id"] in ids]
    gold = {g["id"]: g for g in map(json.loads,
                                    (FILE.parent / "pit_gold_results.jsonl").read_text().splitlines())}

    mlflow.set_tracking_uri("databricks")
    mlflow.set_experiment(experiment())
    env = Env(settings.claude_endpoint())
    ctx = context(a.arm)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S")
    name = f"amc-{'stress-' if SCENARIO == 'stress' else ''}pit-{a.arm}-{stamp}"
    RAW.mkdir(parents=True, exist_ok=True)
    rows, stopped = [], False
    with mlflow.start_run(run_name=name), (RAW / f"{name}.jsonl").open("w", encoding="utf-8") as out:
        mlflow.log_params({"arm": a.arm, "repeats": a.repeats, "scenario": SCENARIO,
                           "addendum": "D_amc_point_in_time", "context_chars": len(ctx)})
        for rep in range(1, a.repeats + 1):
            for q in qs:
                if spent() >= a.budget:
                    print(f"BUDGET STOP at ${spent():.2f}")
                    stopped = True
                    break
                start = time.time()
                try:
                    final, got, usage = answer(env, ctx, q["question"])
                    error = got.get("error")
                except Exception as exc:  # a crash counts as wrong
                    final, got, usage, error = {"sql": None}, {}, None, repr(exc)[:500]
                secs = round(time.time() - start, 2)
                correct, hits, kind = grade(got, gold[q["id"]])
                row = {"id": q["id"], "qid": q["qid"], "as_of": q["as_of"], "control": q["control"],
                       "repeat": rep, "arm": a.arm, "correct": correct, "kind": kind, "stale": hits,
                       "seconds": secs, "sql": final.get("sql"), "answer": final.get("answer"),
                       "error": error, "calls": usage.calls if usage else 0,
                       "prompt_tokens": usage.prompt_tokens if usage else 0,
                       "completion_tokens": usage.completion_tokens if usage else 0,
                       "cached_tokens": usage.cached_tokens if usage else 0,
                       "cache_write_tokens": usage.cache_write_tokens if usage else 0,
                       "notes": usage.notes if usage else []}
                row["usd"] = round(row_cost(row), 5)
                row["usd_uncached"] = round((row["prompt_tokens"] * 2 + row["completion_tokens"] * 10) / 1e6, 5)
                rows.append(row)
                out.write(json.dumps(row) + "\n")
                out.flush()
                print(f"{q['id']} r{rep} {kind:10} {secs:6}s tok={row['prompt_tokens']}+"
                      f"{row['completion_tokens']} ${row['usd']:.4f} {hits or ''}")
            if stopped:
                break
        n = len(rows) or 1
        summary = {"run": name, "accuracy": sum(r["correct"] for r in rows) / n,
                   "current_rate": sum(r["kind"] == "current" for r in rows) / n,
                   "other_date_rate": sum(r["kind"] == "other_date" for r in rows) / n,
                   "avg_prompt_tokens": sum(r["prompt_tokens"] for r in rows) / n,
                   "usd": sum(r["usd"] for r in rows), "pit_total_usd": spent(), "stopped": stopped}
        mlflow.log_metrics({k: v for k, v in summary.items() if isinstance(v, (int, float))})
        print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
