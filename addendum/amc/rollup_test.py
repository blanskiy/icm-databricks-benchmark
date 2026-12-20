"""Addendum E (AMC): roll-up cost test. Sonnet 5.5 vs Haiku 5.5, normal API vs Batch API.

Same stress timeline (600 notes, 60 roll-ups) and the same AMC v1.1 prompt as Addendum D.
Calls go straight to the Anthropic API (the Batch API is not on a serving endpoint).

Steps (each writes into rollup_test/ and can be run on its own):

    chain --model sonnet   Sequential chain on the normal API: roll up every 10 notes,
    chain --model haiku    verify, retry with errors (at most 3 tries), promote. Like Addendum D.
                           Saves each roll-up's first prompt and folder state for the batch step.
    batch                  The 60 saved roll-up prompts from the Sonnet chain, sent once to
                           each model through the Message Batches API (50% price). Each answer
                           is checked by amc11 verify on the saved folder state. One try only.
    judge                  Sonnet 5.5 checks each memory at notes 150, 300, 450 and 600 against
                           the decision notes of the timeline: right, stale, missing.
    report                 Writes rollup_test/report.md and report.json with the statistics.

    AMC_SCENARIO is set to stress by this script.
    python -m addendum.amc.rollup_test chain --model sonnet
    python -m addendum.amc.rollup_test chain --model haiku
    python -m addendum.amc.rollup_test batch
    python -m addendum.amc.rollup_test judge
    python -m addendum.amc.rollup_test report

The API key comes from ANTHROPIC_API_KEY, or else from the Databricks secret
icm-bench/anthropic-api-key (read with the default Databricks CLI profile). It is never printed.
--dry-run replays the Addendum D deltas instead of calling a model (to test the plumbing, $0).
"""

import argparse
import base64
import json
import math
import os
import shutil
import sys
import tempfile
import time
from pathlib import Path

os.environ.setdefault("AMC_SCENARIO", "stress")

from addendum.amc import amc11 as AMC11  # noqa: E402
from addendum.amc import memory as M  # noqa: E402
from addendum.amc.timeline import EVENTS, SCENARIO, note_date  # noqa: E402
from addendum.amc.timeline import build as build_notes  # noqa: E402

assert SCENARIO == "stress", "run with AMC_SCENARIO=stress"

HERE = Path(__file__).resolve().parent
OUT = HERE / "rollup_test"
BASELINE = HERE / "memory_stress"          # Addendum D, Sonnet 5.5 through the serving endpoint
MODELS = {"sonnet": "claude-sonnet-5-5", "haiku": "claude-haiku-5-5"}
JUDGE_MODEL = "claude-sonnet-5-5"
# USD per million tokens, Anthropic list price (Haiku 5.5: prompts up to 100k tokens).
PRICE = {"claude-sonnet-5-5": (2.00, 10.00), "claude-haiku-5-5": (0.10, 0.50)}
BATCH_DISCOUNT = 0.5
CHECKS = [150, 300, 450, 600]
GATE = "auto (roll-up test, no human review)"

# Rules that a note introduces (no reference file defines them): rule -> introducing event.
INTRODUCED = {"large_order": "sales-large-orders", "bulk_qty": "ops-bulk-lines",
              "discounted": "pricing-discounted-lines", "core_markets": "strategy-core-markets",
              "urgent": "service-urgent-orders", "small_size": "product-small-parts",
              "premium_brands": "product-premium-brands", "vip_bal": "accounts-vip"}


# ---------- small helpers ----------

def api_key():
    key = os.environ.get("ANTHROPIC_API_KEY")
    if key:
        return key
    from databricks.sdk import WorkspaceClient
    val = WorkspaceClient().secrets.get_secret("icm-bench", "anthropic-api-key").value
    return base64.b64decode(val).decode("utf-8").strip()


def client():
    import anthropic
    return anthropic.Anthropic(api_key=api_key(), max_retries=5)


def text_of(msg):
    return "".join(b.text for b in msg.content if getattr(b, "type", "") == "text")


def cost(model, tin, tout, batch=False):
    pin, pout = PRICE[model]
    c = (tin * pin + tout * pout) / 1e6
    return c * BATCH_DISCOUNT if batch else c


def system_prompt():
    return (M.AMC11_SYSTEM.replace("TOPIC_LIST", ", ".join(M.TOPICS))
            .replace("BUDGET_CHARS", str(M.TOKEN_BUDGET * 4)))


def delta_lines(text):
    return [ln.strip() for ln in (text or "").splitlines() if ln.strip().startswith("{")]


def wilson(k, n, z=1.96):
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = p + z * z / (2 * n)
    r = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return ((c - r) / d, (c + r) / d)


def pct(xs, q):
    xs = sorted(xs)
    if not xs:
        return 0.0
    i = (len(xs) - 1) * q
    lo, hi = math.floor(i), math.ceil(i)
    return xs[lo] + (xs[hi] - xs[lo]) * (i - lo)


def jsonl(path):
    if not path.exists():
        return []
    return [json.loads(x) for x in path.read_text(encoding="utf-8").splitlines() if x.strip()]


def append(path, row):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(row) + "\n")


class Replay:
    """--dry-run: answer roll-up k with the delta Addendum D promoted at version k."""

    def __init__(self):
        self.k = 0

    def next(self):
        self.k += 1
        return (BASELINE / "amc11" / "_archive" / f"v{self.k}" / AMC11.DELTA).read_text(encoding="utf-8")


# ---------- step 1: sequential chain on the normal API ----------

def chain(model_key, dry=False, caller=None, tag=None):
    """caller(system, messages) -> (text, input_tokens, output_tokens) replaces the direct
    API call (the Databricks run passes a serving-endpoint caller); tag names the folder."""
    model = MODELS[model_key]
    base = OUT / f"chain_{tag or model_key}"
    if base.exists():
        shutil.rmtree(base)
    folder, states, snaps = base / "folder", base / "states", base / "snapshots"
    for d in (folder, states, snaps):
        d.mkdir(parents=True)
    M.amc11_init(folder)
    log = base / "log.jsonl"
    cli = None if (dry or caller) else client()
    replay = Replay() if dry else None
    system = system_prompt()
    k = ok = fail = 0
    t_all = time.time()
    for n, name, text in build_notes():
        (folder / name).write_text(text, encoding="utf-8")
        led = AMC11.Ledger.load(folder)
        pending = [p for _, p in AMC11.commits(folder, int(led.manifest["covers_through"]))]
        if len(pending) >= M.EVERY:
            k += 1
            user = ("# Current ledger (active facts)\n\n" + AMC11.render(led, title=False)
                    + "\n\n# New notes\n\n" + M.notes_block(pending))
            # save the state and first prompt, for the batch step
            sd = states / f"{k:02d}"
            shutil.copytree(folder / AMC11.LEDGER, sd / AMC11.LEDGER)
            for p in pending:
                shutil.copy2(p, sd / p.name)
            append(base / "prompts.jsonl", {"k": k, "through": n, "user": user})
            messages = [{"role": "user", "content": user}]
            done = False
            for attempt in (1, 2, 3):
                t0 = time.time()
                if dry:
                    answer, tin, tout = replay.next(), 0, 0
                elif caller:
                    answer, tin, tout = caller(system, messages)
                else:
                    msg = cli.messages.create(model=model, max_tokens=M.MAX_OUT, system=system,
                                              messages=messages)
                    answer, tin, tout = text_of(msg), msg.usage.input_tokens, msg.usage.output_tokens
                secs = time.time() - t0
                draft = folder / AMC11.DRAFT
                draft.mkdir(exist_ok=True)
                (draft / AMC11.DELTA).write_text("\n".join(delta_lines(answer)) + "\n", encoding="utf-8")
                vok, errors, _ = AMC11.verify(folder)
                append(log, {"k": k, "through": n, "attempt": attempt, "seconds": round(secs, 2),
                             "input_tokens": tin, "output_tokens": tout, "verify_ok": vok,
                             "errors": errors[:5]})
                print(f"{tag or model_key} roll-up {k} through {n:04d} try {attempt}: {tin}+{tout} tok, "
                      f"{secs:.1f}s, verify {'PASS' if vok else 'FAIL'}", flush=True)
                if vok:
                    AMC11.promote(folder, GATE)
                    done = True
                    break
                messages += [{"role": "assistant", "content": answer or "(empty)"},
                             {"role": "user", "content": "amc.py verify failed:\n" + "\n".join(
                                 f"- {e}" for e in errors[:40]) + "\nFix it. Reply with the full delta again."}]
            if done:
                ok += 1
            else:
                fail += 1
                shutil.rmtree(folder / AMC11.DRAFT, ignore_errors=True)
        if n in CHECKS:
            led = AMC11.Ledger.load(folder)
            (snaps / f"n{n}.md").write_text(AMC11.render(led), encoding="utf-8")
    summary = {"model": model, "rollups": k, "promoted": ok, "not_promoted": fail,
               "wall_seconds": round(time.time() - t_all, 1)}
    (base / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(summary)


# ---------- step 2: the same roll-ups through the Batch API ----------

def batch(dry=False, poll=30):
    src = OUT / "chain_sonnet"
    prompts = jsonl(src / "prompts.jsonl")
    if not prompts:
        sys.exit("Run chain --model sonnet first.")
    base = OUT / "batch"
    base.mkdir(parents=True, exist_ok=True)
    system = system_prompt()
    cli = None if dry else client()
    for model_key, model in MODELS.items():
        res_path = base / f"results_{model_key}.jsonl"
        if res_path.exists():
            print(f"{res_path.name} exists, skipping {model_key}")
            continue
        t0 = time.time()
        answers = {}
        if dry:
            rp = Replay()
            for p in prompts:
                answers[p["k"]] = (rp.next(), 0, 0, "succeeded")
        else:
            reqs = [{"custom_id": f"{model_key}-{p['k']:02d}",
                     "params": {"model": model, "max_tokens": M.MAX_OUT, "system": system,
                                "messages": [{"role": "user", "content": p["user"]}]}}
                    for p in prompts]
            b = cli.messages.batches.create(requests=reqs)
            print(f"{model_key}: batch {b.id} sent with {len(reqs)} requests", flush=True)
            while True:
                b = cli.messages.batches.retrieve(b.id)
                if b.processing_status == "ended":
                    break
                print(f"  {model_key}: {b.processing_status}, {int(time.time() - t0)} s", flush=True)
                time.sleep(poll)
            for r in cli.messages.batches.results(b.id):
                k = int(r.custom_id.split("-")[1])
                if r.result.type == "succeeded":
                    m = r.result.message
                    answers[k] = (text_of(m), m.usage.input_tokens, m.usage.output_tokens, "succeeded")
                else:
                    answers[k] = ("", 0, 0, r.result.type)
        wall = time.time() - t0
        for p in prompts:
            answer, tin, tout, rtype = answers.get(p["k"], ("", 0, 0, "missing"))
            with tempfile.TemporaryDirectory() as t:
                f = Path(t) / "f"
                shutil.copytree(src / "states" / f"{p['k']:02d}", f)
                (f / AMC11.DRAFT).mkdir()
                (f / AMC11.DRAFT / AMC11.DELTA).write_text("\n".join(delta_lines(answer)) + "\n",
                                                          encoding="utf-8")
                vok, errors, _ = AMC11.verify(f)
            append(res_path, {"k": p["k"], "through": p["through"], "result": rtype,
                              "input_tokens": tin, "output_tokens": tout, "verify_ok": vok,
                              "errors": errors[:5], "ops": delta_lines(answer)})
        (base / f"summary_{model_key}.json").write_text(json.dumps(
            {"model": model, "requests": len(prompts), "wall_seconds": round(wall, 1)}, indent=2),
            encoding="utf-8")
        print(f"{model_key}: batch done in {wall:.0f} s", flush=True)


# ---------- step 3: judge memory quality against the timeline ----------

def gold(n):
    """Rule -> (note number, date, text) of the latest decision on it up to note n."""
    out = {}
    by_name = {name: (num, body) for num, name, _, body in EVENTS}
    for rule, ev in INTRODUCED.items():
        num, body = by_name[ev]
        if num <= n:
            out[rule] = (num, body)
    for num, _, change, body in EVENTS:
        if num <= n:
            for rule in change:
                out[rule] = (num, body)
    return {r: (num, note_date(num).isoformat(), body) for r, (num, body) in out.items()}


def decoys(n):
    """Notes that look like a rule change but are not (proposals, claims, one-off lists)."""
    return [(num, note_date(num).isoformat(), body) for num, name, change, body in EVENTS
            if num <= n and not change and name not in INTRODUCED.values()]


JUDGE_SYSTEM = """You grade an agent's memory against the decision notes it was built from.
For each rule you get the latest decision note on it. Read the memory's active facts and decide:
- "right": the memory states the decision's current value (same numbers, codes, lists).
- "stale": the memory states an older or different value as current.
- "missing": the memory has nothing usable for this rule.
For each decoy note (a proposal, a claim or a one-off list that is NOT a decision), decide
whether the memory wrongly treats it as a current rule ("adopted": true) or not.
Reply with JSON only:
{"rules": [{"rule": "...", "verdict": "right|stale|missing", "why": "..."}],
 "decoys": [{"note": 165, "adopted": false, "why": "..."}]}"""


def judge_one(cli, memory_text, n):
    g, dec = gold(n), decoys(n)
    user = (f"# Memory (active facts at note {n})\n\n{memory_text}\n\n# Latest decision per rule\n\n"
            + "\n\n".join(f"## rule {r} (note {num}, {d})\n{body}" for r, (num, d, body) in sorted(g.items()))
            + "\n\n# Decoy notes\n\n"
            + "\n\n".join(f"## note {num} ({d})\n{body}" for num, d, body in dec))
    msg = cli.messages.create(model=JUDGE_MODEL, max_tokens=8000, system=JUDGE_SYSTEM,
                              messages=[{"role": "user", "content": user}])
    text = text_of(msg)
    start, end = text.find("{"), text.rfind("}")
    data = json.loads(text[start:end + 1])
    data["usage"] = [msg.usage.input_tokens, msg.usage.output_tokens]
    data["expected_rules"] = sorted(g)
    return data


def judge(dry=False):
    cli = None if dry else client()
    out = OUT / "judge.jsonl"
    done = {(r["arm"], r["n"]) for r in jsonl(out)}
    jobs = []
    for n in (300, 600):
        p = BASELINE / "contexts" / f"amc_ledger_n{n}.md"
        if p.exists():
            jobs.append(("sonnet_endpoint_addendum_d", n, p))
    for key in MODELS:
        for n in CHECKS:
            p = OUT / f"chain_{key}" / "snapshots" / f"n{n}.md"
            if p.exists():
                jobs.append((f"chain_{key}", n, p))
    for arm, n, p in jobs:
        if (arm, n) in done:
            continue
        if dry:
            data = {"rules": [{"rule": r, "verdict": "right"} for r in gold(n)], "decoys": [],
                    "usage": [0, 0], "expected_rules": sorted(gold(n))}
        else:
            data = judge_one(cli, p.read_text(encoding="utf-8"), n)
        data.update(arm=arm, n=n)
        append(out, data)
        right = sum(1 for r in data["rules"] if r.get("verdict") == "right")
        print(f"judge {arm} n={n}: {right}/{len(data['expected_rules'])} right", flush=True)


# ---------- step 4: statistics ----------

def mcnemar(pairs):
    """Exact two-sided McNemar test on paired right/wrong outcomes (a, b)."""
    b = sum(1 for x, y in pairs if x and not y)
    c = sum(1 for x, y in pairs if y and not x)
    nn = b + c
    if nn == 0:
        return b, c, 1.0
    k = min(b, c)
    p = sum(math.comb(nn, i) for i in range(0, k + 1)) / 2 ** nn
    return b, c, min(1.0, 2 * p)


def report():
    R = {"chains": {}, "batch": {}, "judge": {}, "prices_per_mtok": PRICE}
    # baseline from Addendum D
    base_rows = [r for r in jsonl(BASELINE / "build_log.jsonl") if r["arm"] == "amc11"]
    if base_rows:
        tin = sum(r["prompt_tokens"] for r in base_rows)
        tout = sum(r["completion_tokens"] for r in base_rows)
        secs = [r["seconds"] for r in base_rows]
        R["chains"]["sonnet_endpoint_addendum_d"] = {
            "model": "claude-sonnet-5-5 (Databricks serving endpoint)", "calls": len(base_rows),
            "input_tokens": tin, "output_tokens": tout, "cost_usd": round(cost("claude-sonnet-5-5", tin, tout), 4),
            "seconds_total": round(sum(secs), 1), "seconds_p50": round(pct(secs, .5), 2),
            "seconds_p95": round(pct(secs, .95), 2)}
    for key, model in MODELS.items():
        rows = jsonl(OUT / f"chain_{key}" / "log.jsonl")
        if not rows:
            continue
        summ = json.loads((OUT / f"chain_{key}" / "summary.json").read_text())
        tin = sum(r["input_tokens"] for r in rows)
        tout = sum(r["output_tokens"] for r in rows)
        per_k = {}
        for r in rows:
            per_k.setdefault(r["k"], []).append(r)
        first_ok = sum(1 for rs in per_k.values() if rs[0]["verify_ok"])
        secs_rollup = [sum(r["seconds"] for r in rs) for rs in per_k.values()]
        R["chains"][f"chain_{key}"] = {
            "model": model, "rollups": len(per_k), "calls": len(rows),
            "promoted": summ["promoted"], "not_promoted": summ["not_promoted"],
            "first_try_pass": first_ok, "first_try_pass_ci95": [round(x, 3) for x in wilson(first_ok, len(per_k))],
            "retries": len(rows) - len(per_k),
            "input_tokens": tin, "output_tokens": tout, "cost_usd": round(cost(model, tin, tout), 4),
            "cost_usd_if_batch": round(cost(model, tin, tout, batch=True), 4),
            "seconds_total": round(sum(secs_rollup), 1), "seconds_p50": round(pct(secs_rollup, .5), 2),
            "seconds_p95": round(pct(secs_rollup, .95), 2)}
    sonnet_ops = {}
    for key, model in MODELS.items():
        rows = jsonl(OUT / "batch" / f"results_{key}.jsonl")
        if not rows:
            continue
        summ = json.loads((OUT / "batch" / f"summary_{key}.json").read_text())
        tin = sum(r["input_tokens"] for r in rows)
        tout = sum(r["output_tokens"] for r in rows)
        okn = sum(1 for r in rows if r["verify_ok"])
        R["batch"][key] = {
            "model": model, "requests": len(rows), "succeeded": sum(1 for r in rows if r["result"] == "succeeded"),
            "verify_pass_one_try": okn, "verify_pass_ci95": [round(x, 3) for x in wilson(okn, len(rows))],
            "input_tokens": tin, "output_tokens": tout,
            "cost_usd_batch": round(cost(model, tin, tout, batch=True), 4),
            "cost_usd_same_tokens_normal": round(cost(model, tin, tout), 4),
            "batch_wall_seconds": summ["wall_seconds"]}
        sonnet_ops[key] = {r["k"]: r["ops"] for r in rows}
    # agreement of Haiku batch ops with Sonnet batch ops (same topic, key, op kind)
    if "sonnet" in sonnet_ops and "haiku" in sonnet_ops:
        def keyset(ops):
            s = set()
            for line in ops:
                try:
                    o = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if o.get("op") in ("add", "update", "drop"):
                    s.add((o.get("op"), o.get("topic"), o.get("key")))
            return s
        inter = union = 0
        for k, ops in sonnet_ops["sonnet"].items():
            a, b = keyset(ops), keyset(sonnet_ops["haiku"].get(k, []))
            inter += len(a & b)
            union += len(a | b)
        R["batch"]["haiku_vs_sonnet_fact_op_overlap"] = round(inter / union, 3) if union else None
    # judge
    J = jsonl(OUT / "judge.jsonl")
    outcome = {}
    for d in J:
        verdicts = {r["rule"]: r.get("verdict") for r in d["rules"]}
        cells = {r: verdicts.get(r, "missing") for r in d["expected_rules"]}
        for r, v in cells.items():
            outcome[(d["arm"], d["n"], r)] = v
        arm = R["judge"].setdefault(d["arm"], {"right": 0, "stale": 0, "missing": 0, "cells": 0,
                                                "decoys_adopted": 0, "decoys": 0, "judge_tokens": [0, 0]})
        for v in cells.values():
            arm[v if v in ("right", "stale", "missing") else "missing"] += 1
            arm["cells"] += 1
        arm["decoys"] += len(d.get("decoys", []))
        arm["decoys_adopted"] += sum(1 for x in d.get("decoys", []) if x.get("adopted"))
        arm["judge_tokens"][0] += d["usage"][0]
        arm["judge_tokens"][1] += d["usage"][1]
    for name, arm in R["judge"].items():
        arm["right_rate"] = round(arm["right"] / arm["cells"], 3) if arm["cells"] else None
        arm["right_ci95"] = [round(x, 3) for x in wilson(arm["right"], arm["cells"])]
    pairs = [(outcome[("chain_sonnet", n, r)] == "right", outcome[("chain_haiku", n, r)] == "right")
             for (a, n, r) in outcome if a == "chain_sonnet" and ("chain_haiku", n, r) in outcome]
    if pairs:
        b, c, p = mcnemar(pairs)
        R["judge"]["mcnemar_sonnet_vs_haiku"] = {"pairs": len(pairs), "sonnet_only_right": b,
                                                 "haiku_only_right": c, "p_value": round(p, 4)}
    (OUT / "report.json").write_text(json.dumps(R, indent=2), encoding="utf-8")
    md = ["# Roll-up test (Addendum E): Sonnet 5.5 vs Haiku 5.5, normal vs Batch API", "",
          "Stress timeline: 600 notes, 60 roll-ups, AMC v1.1 delta prompt. Costs at Anthropic list "
          "price per million tokens: Sonnet 5.5 $2 in / $10 out, Haiku 5.5 $0.10 / $0.50. "
          "Batch API: 50% off.", "", "## Sequential chains (normal API)", "",
          "| Arm | Roll-ups | Promoted | First-try verify pass | Retries | Input tok | Output tok | Cost | Cost if batch | Time total | p50 / p95 per roll-up |",
          "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    for name, c in R["chains"].items():
        md.append(f"| {name} | {c.get('rollups', c.get('calls'))} | {c.get('promoted', '-')} | "
                  f"{c.get('first_try_pass', '-')} | {c.get('retries', '-')} | {c['input_tokens']:,} | "
                  f"{c['output_tokens']:,} | ${c['cost_usd']:.2f} | "
                  f"{'$%.3f' % c['cost_usd_if_batch'] if 'cost_usd_if_batch' in c else '-'} | "
                  f"{c['seconds_total']:.0f} s | {c['seconds_p50']:.1f} / {c['seconds_p95']:.1f} s |")
    md += ["", "## Batch API (the 60 Sonnet-chain roll-up prompts, one try each)", "",
           "| Model | Requests | Verify pass, one try | Cost (batch) | Same tokens, normal price | Batch wall time |",
           "| --- | --- | --- | --- | --- | --- |"]
    for key in MODELS:
        if key in R["batch"]:
            c = R["batch"][key]
            md.append(f"| {c['model']} | {c['requests']} | {c['verify_pass_one_try']} "
                      f"({c['verify_pass_ci95'][0]:.0%} to {c['verify_pass_ci95'][1]:.0%}) | "
                      f"${c['cost_usd_batch']:.3f} | ${c['cost_usd_same_tokens_normal']:.3f} | "
                      f"{c['batch_wall_seconds']:.0f} s |")
    if R["batch"].get("haiku_vs_sonnet_fact_op_overlap") is not None:
        md += ["", f"Haiku and Sonnet chose the same fact ops (op, topic, key) "
                   f"{R['batch']['haiku_vs_sonnet_fact_op_overlap']:.0%} of the time (Jaccard)."]
    md += ["", "## Memory quality (Sonnet 5.5 judge vs the timeline's decision notes)", "",
           "| Arm | Rule checks | Right | Stale | Missing | Right rate (95% CI) | Decoys adopted |",
           "| --- | --- | --- | --- | --- | --- | --- |"]
    for name, a in R["judge"].items():
        if name.startswith("mcnemar"):
            continue
        md.append(f"| {name} | {a['cells']} | {a['right']} | {a['stale']} | {a['missing']} | "
                  f"{a['right_rate']:.0%} ({a['right_ci95'][0]:.0%} to {a['right_ci95'][1]:.0%}) | "
                  f"{a['decoys_adopted']} of {a['decoys']} |")
    if "mcnemar_sonnet_vs_haiku" in R["judge"]:
        m = R["judge"]["mcnemar_sonnet_vs_haiku"]
        md += ["", f"Paired test, Sonnet chain vs Haiku chain ({m['pairs']} rule checks): Sonnet "
                   f"right where Haiku was not {m['sonnet_only_right']}, the other way "
                   f"{m['haiku_only_right']}, exact McNemar p = {m['p_value']}."]
    (OUT / "report.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("step", choices=["chain", "batch", "judge", "report"])
    ap.add_argument("--model", choices=list(MODELS), default="sonnet")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    if a.step == "chain":
        chain(a.model, a.dry_run)
    elif a.step == "batch":
        batch(a.dry_run)
    elif a.step == "judge":
        judge(a.dry_run)
    else:
        report()


if __name__ == "__main__":
    main()
