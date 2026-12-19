"""Addendum D (AMC): answer the 80 questions with seven kinds of memory and grade them.

Arms (what the agent reads besides the reference files metrics.md, rules.md, schema.md):
    none     nothing else (control: the original rulebook only)
    full     every note up to the snapshot
    window   the last 20 notes
    amc      AMC v1.0: the prose checkpoint.md written by the LLM, plus the notes after it
    amc_ledger  AMC v1.1: checkpoint.md generated from the key-value ledger, plus newer notes
    amc_topics  AMC v1.1, split by topic: one small call picks the topics, then the agent
             loads only those ledger slices plus the newer notes
    summary  the LLM-rewritten summary.md plus the notes after it

One model call writes the SQL. If the SQL fails, the agent gets the error and one more try.
Prompt caching is on for every arm (cache_control on the context block). Costs are reported
both as billed and as if nothing was cached.

    [AMC_SCENARIO=stress] python -m addendum.amc.run_amc --arm amc [--snapshots 25,50] [--ids q01,q02] [--repeats 2]
                                   [--budget 30]
"""

import argparse
import glob
import json
import time
from datetime import datetime, timezone

import mlflow

import settings
from addendum.amc.memory import MEM, TOPICS, notes_block
from addendum.amc.questions import DATA, SNAPSHOTS
from addendum.amc.timeline import NOTES, SCENARIO
from addendum.scale.agents import ScaleUsage
from addendum.scale.run_scale import row_cost
from agents.common import ROOT, Env, parse_final, ref, text_of
from eval.grade import same_result
from settings import experiment

ARMS = ["none", "full", "window", "amc", "amc_ledger", "amc_topics", "summary"]
WINDOW = 20
MAX_TOKENS = 4000

HEADER = """You are a data analyst for the TPC-H company. Answer business questions about
samples.tpch with one correct Databricks SQL query.

The reference files below are the original rulebook. The project notes and memory after them
record later team decisions. When a later decision changes a rule, the newest decision wins.
A proposal is not a decision.

"""

FINAL = ('Reply with ONLY one JSON object on the last line: '
         '{"sql": "<one SELECT on samples.tpch>", "answer": "<one short sentence>"}')


def notes_upto(n, first=1):
    return sorted(p for p in NOTES.glob("*.md") if first <= int(p.name[:4]) <= n)


def memory_text(arm, n):
    if arm == "none":
        return ""
    if arm == "full":
        return "# Project notes, oldest first\n\n" + notes_block(notes_upto(n))
    if arm == "window":
        return ("# Project notes, the last 20, oldest first\n\n"
                + notes_block(notes_upto(n, first=n - WINDOW + 1)))
    return (MEM / "contexts" / f"{arm}_n{n:03d}.md").read_text(encoding="utf-8")


ROUTE = """Pick the memory topics needed to answer the question correctly.
Topics: {topics}.
Pick every topic whose rules could change the SQL (time periods, metric definitions, segments,
rounding). Reply with ONLY a JSON list of topic names."""


def route(env, question, usage):
    resp = env.client.chat.completions.create(
        model=env.endpoint, max_tokens=MAX_TOKENS,
        messages=[{"role": "system", "content": ROUTE.format(topics="; ".join(f"{t} ({d})" for t, d in TOPICS.items()))},
                  {"role": "user", "content": question}])
    usage.add(resp)
    text = text_of(resp.choices[0].message.content)
    try:
        picked = json.loads(text[text.index("["):text.rindex("]") + 1])
    except ValueError:
        usage.notes.append("route_unparsed")
        return list(TOPICS)
    return [t for t in picked if t in TOPICS]


def topics_memory(n, topics):
    d = json.loads((MEM / "contexts" / f"amc_topics_n{n:03d}.json").read_text(encoding="utf-8"))
    led = ""
    if d["through"]:
        led = (f"# Memory ledger, topics: {', '.join(topics) or 'none'} "
               f"(generated from the approved ledger, notes 0001-{d['through']:04d})\n\n"
               + "\n".join(d["slices"][t] for t in sorted(topics) if t in d["slices"]))
    return led + d["tail"]


def context(arm, n, mem=None):
    body = (HEADER + "# reference/metrics.md\n" + ref("metrics.md")
            + "\n\n# reference/rules.md\n" + ref("rules.md")
            + "\n\n# reference/schema.md\n" + ref("schema.md"))
    mem = memory_text(arm, n) if mem is None else mem
    return body + ("\n\n" + mem if mem else "")


def answer(env, arm, n, question):
    usage = ScaleUsage()
    mem = None
    if arm == "amc_topics":
        picked = route(env, question, usage)
        usage.notes.append("topics=" + "|".join(picked))
        mem = topics_memory(n, picked)
    system = [{"type": "text", "text": context(arm, n, mem), "cache_control": {"type": "ephemeral"}},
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
    total = 0.0
    for f in glob.glob(str(ROOT / "results" / "raw" / "amc-*.jsonl")):
        total += sum(json.loads(x).get("usd", 0) for x in open(f, encoding="utf-8") if x.strip())
    for build in glob.glob(str(MEM.parent / "memory*" / "build_log.jsonl")):
        total += sum(row_cost(json.loads(x)) for x in open(build, encoding="utf-8") if x.strip())
    return total


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--arm", required=True, choices=ARMS)
    ap.add_argument("--snapshots", default=",".join(map(str, SNAPSHOTS)))
    ap.add_argument("--ids", default="", help="question templates, e.g. q01,q05")
    ap.add_argument("--repeats", type=int, default=2)
    ap.add_argument("--budget", type=float, default=30.0, help="stop when addendum spend hits this")
    a = ap.parse_args()
    snaps = [int(s) for s in a.snapshots.split(",")]
    ids = set(filter(None, a.ids.split(",")))

    qs = [json.loads(x) for x in (DATA / "questions.jsonl").read_text().splitlines()]
    qs = [q for q in qs if q["snapshot"] in snaps and (not ids or q["qid"] in ids)]
    gold = {g["id"]: g for g in map(json.loads, (DATA / "gold_results.jsonl").read_text().splitlines())}

    mlflow.set_tracking_uri("databricks")
    mlflow.set_experiment(experiment())
    env = Env(settings.claude_endpoint())
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S")
    name = f"amc-{'stress-' if SCENARIO == 'stress' else ''}{a.arm}-{stamp}"
    out_path = ROOT / "results" / "raw" / f"{name}.jsonl"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    rows, stopped = [], False
    with mlflow.start_run(run_name=name), out_path.open("w", encoding="utf-8") as out:
        mlflow.log_params({"arm": a.arm, "snapshots": a.snapshots, "repeats": a.repeats,
                           "scenario": SCENARIO,
                           "addendum": "D_amc"})
        for rep in range(1, a.repeats + 1):
            for q in qs:
                if spent() >= a.budget:
                    print(f"BUDGET STOP at ${spent():.2f}")
                    stopped = True
                    break
                start = time.time()
                try:
                    final, got, usage = answer(env, a.arm, q["snapshot"], q["question"])
                    error = got.get("error")
                except Exception as exc:  # a crash counts as wrong
                    final, got, usage, error = {"sql": None}, {}, None, repr(exc)[:500]
                secs = round(time.time() - start, 2)
                g = gold[q["id"]]
                correct = "rows" in got and same_result(got["rows"], g["rows"])
                stale = [lbl for lbl, r in g["stale"].items()
                         if not correct and "rows" in got and same_result(got["rows"], r)]
                row = {"id": q["id"], "snapshot": q["snapshot"], "qid": q["qid"], "repeat": rep,
                       "arm": a.arm, "correct": correct, "stale": stale, "seconds": secs,
                       "sql": final.get("sql"), "answer": final.get("answer"), "error": error,
                       "calls": usage.calls if usage else 0,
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
                print(f"{q['id']} r{rep} {'OK   ' if correct else 'STALE' if stale else 'BAD  '} "
                      f"{secs:6}s tok={row['prompt_tokens']}+{row['completion_tokens']} "
                      f"cached={row['cached_tokens']} ${row['usd']:.4f} {stale or ''}")
            if stopped:
                break
        n = len(rows) or 1
        summary = {"run": name, "accuracy": sum(r["correct"] for r in rows) / n,
                   "stale_rate": sum(bool(r["stale"]) for r in rows) / n,
                   "avg_prompt_tokens": sum(r["prompt_tokens"] for r in rows) / n,
                   "usd": sum(r["usd"] for r in rows), "addendum_total_usd": spent(),
                   "stopped": stopped}
        mlflow.log_metrics({k: v for k, v in summary.items() if isinstance(v, (int, float))})
        print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
