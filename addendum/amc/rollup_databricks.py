"""Addendum E on Databricks: the roll-up test through serving endpoints and ai_query.

Same 600-note stress timeline, same 60 roll-ups and the same AMC v1.1 prompt as rollup_test.py.
Here every model call goes through Databricks:

    chains   Before: Sonnet 5.5, one roll-up at a time, through a serving endpoint. Verify,
             retry with errors (at most 3 tries), promote. (--with-haiku-chain adds Haiku.)
    batch    After: all 60 roll-up prompts of the Sonnet chain in ONE ai_query statement with
             Haiku 5.5 on the serverless SQL warehouse (Databricks batch inference). One try
             each, then amc11 verify on the saved folder state. (--with-sonnet-batch adds Sonnet.)
    judge    Sonnet 5.5 checks the chain's memory at notes 150, 300, 450, 600 against the
             timeline's decision notes (right, stale, missing).
    usage    Real tokens (system.serving.endpoint_usage) and real DBUs (system.billing.usage)
             for the run window.
    report   rollup_test/databricks/report.md and report.json: the improvement statistics.

Run everything in one go (stops if the Claude spend passes --cap, default $10):

    python -m addendum.amc.rollup_databricks all

Or one step at a time: probe, chains, batch, judge, usage, report.

Needs: Databricks CLI login (default profile), ICM_WAREHOUSE_ID (serverless SQL warehouse),
and the secret icm-bench/anthropic-api-key for the external-model endpoints. The key is never
read or printed by this script; Databricks passes it to Anthropic.
"""

import argparse
import json
import os
import shutil
import sys
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path

os.environ.setdefault("AMC_SCENARIO", "stress")

from addendum.amc import amc11 as AMC11  # noqa: E402
from addendum.amc import memory as M  # noqa: E402
from addendum.amc import rollup_test as RT  # noqa: E402

OUT = RT.OUT / "databricks"
STATE = OUT / "run.json"
SECRET = "{{secrets/icm-bench/anthropic-api-key}}"
# Databricks-hosted names first (billed in DBU at the same price), then the external-model
# endpoints with your own key (billed by Anthropic). The probe picks the first that answers.
CANDIDATES = {
    "sonnet": ["databricks-claude-sonnet-5-5", "dev_{user}_icm-claude-sonnet-5-5", "icm-claude-sonnet-5-5"],
    "haiku": ["databricks-claude-haiku-5-5", "dev_{user}_icm-claude-haiku-5-5", "icm-claude-haiku-5-5"],
}
NEW_HAIKU = "icm-claude-haiku-5-5"
CATALOG = os.environ.get("ICM_CATALOG", "icm_bench")


# ---------- plumbing ----------

def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def load_state():
    return json.loads(STATE.read_text()) if STATE.exists() else {}


def save_state(**kw):
    s = load_state()
    s.update(kw)
    OUT.mkdir(parents=True, exist_ok=True)
    STATE.write_text(json.dumps(s, indent=2))
    return s


def ws():
    from databricks.sdk import WorkspaceClient
    return WorkspaceClient()


def short_user(w):
    return w.current_user.me().user_name.split("@")[0]


def openai_client(w):
    from openai import OpenAI
    token = w.config.authenticate()["Authorization"].removeprefix("Bearer ")
    return OpenAI(base_url=f"{w.config.host}/serving-endpoints", api_key=token, max_retries=5)


def text_of(content):
    if isinstance(content, list):
        return "".join(b.get("text", "") for b in content if isinstance(b, dict) and b.get("type") == "text")
    return content or ""


def sql(w, statement, timeout_s=1800):
    """Run one statement on the warehouse and return rows (list of lists of strings)."""
    from databricks.sdk.service.sql import StatementState

    from settings import warehouse_id
    r = w.statement_execution.execute_statement(statement=statement, warehouse_id=warehouse_id(),
                                                wait_timeout="50s")
    t0 = time.time()
    while r.status.state in (StatementState.PENDING, StatementState.RUNNING):
        if time.time() - t0 > timeout_s:
            w.statement_execution.cancel_execution(r.statement_id)
            raise SystemExit("SQL statement timed out and was cancelled.")
        time.sleep(5)
        r = w.statement_execution.get_statement(r.statement_id)
    if r.status.state != StatementState.SUCCEEDED:
        raise SystemExit(f"SQL failed: {r.status.error.message if r.status.error else r.status.state}")
    rows = list(r.result.data_array or []) if r.result else []
    chunk = r.result.next_chunk_index if r.result else None
    while chunk is not None:
        c = w.statement_execution.get_statement_result_chunk_n(r.statement_id, chunk)
        rows += c.data_array or []
        chunk = c.next_chunk_index
    return rows


def q(s):
    """SQL string literal."""
    return "'" + s.replace("\\", "\\\\").replace("'", "\\'") + "'"


class Budget:
    """Running Claude spend at list price. Stops the run before it passes the cap."""

    def __init__(self, cap):
        self.cap = cap
        self.spent = load_state().get("claude_usd_so_far", 0.0)

    def add(self, model, tin, tout, batch=False):
        self.spent += RT.cost(model, tin, tout, batch)
        save_state(claude_usd_so_far=round(self.spent, 4))
        if self.spent > self.cap:
            raise SystemExit(f"Stopped: Claude spend ${self.spent:.2f} passed the ${self.cap:.2f} cap.")


# ---------- step 1: probe the routes ($0.0001) ----------

def probe():
    w = ws()
    user = short_user(w)
    cli = openai_client(w)
    names = {e.name for e in w.serving_endpoints.list()}
    routes = {}
    for key, cands in CANDIDATES.items():
        for c in (x.format(user=user) for x in cands):
            if c not in names:
                continue
            try:
                r = cli.chat.completions.create(model=c, messages=[{"role": "user", "content": "Say OK."}],
                                                max_tokens=5)
                routes[key] = {"endpoint": c, "hosted": c.startswith("databricks-"),
                               "reply": text_of(r.choices[0].message.content)[:20]}
                break
            except Exception as e:  # noqa: BLE001 - report and try the next route
                print(f"  {c}: {type(e).__name__}: {str(e)[:160]}")
        print(f"{key}: {routes.get(key, {}).get('endpoint', 'no working endpoint')}")
    save_state(routes=routes, user=user)
    return routes


def make_haiku_endpoint():
    """External-model endpoint for Haiku 5.5 with your key (no cost while idle)."""
    from databricks.sdk.service.serving import (
        AiGatewayConfig,
        AiGatewayRateLimit,
        AiGatewayRateLimitKey,
        AiGatewayRateLimitRenewalPeriod,
        AiGatewayUsageTrackingConfig,
        AnthropicConfig,
        EndpointCoreConfigInput,
        ExternalModel,
        ExternalModelProvider,
        ServedEntityInput,
    )
    w = ws()
    print(f"Creating serving endpoint {NEW_HAIKU} (external model, your Anthropic key) ...")
    w.serving_endpoints.create_and_wait(
        name=NEW_HAIKU,
        config=EndpointCoreConfigInput(name=NEW_HAIKU, served_entities=[ServedEntityInput(
            name="claude-haiku-5-5",
            external_model=ExternalModel(name="claude-haiku-5-5", provider=ExternalModelProvider.ANTHROPIC,
                                         task="llm/v1/chat",
                                         anthropic_config=AnthropicConfig(anthropic_api_key=SECRET)))]),
        ai_gateway=AiGatewayConfig(
            usage_tracking_config=AiGatewayUsageTrackingConfig(enabled=True),
            rate_limits=[AiGatewayRateLimit(calls=60, key=AiGatewayRateLimitKey.ENDPOINT,
                                            renewal_period=AiGatewayRateLimitRenewalPeriod.MINUTE)]))


def routes_or_setup():
    routes = load_state().get("routes") or probe()
    if "sonnet" not in routes:
        sys.exit("No working Sonnet endpoint. Deploy the bundle first (databricks bundle deploy).")
    if "haiku" not in routes:
        make_haiku_endpoint()
        routes = probe()
        if "haiku" not in routes:
            sys.exit("The Haiku endpoint was created but does not answer yet. Run again in a minute.")
    return routes


# ---------- step 2: sequential chains through serving endpoints ----------

def endpoint_caller(cli, endpoint, model, budget):
    def call(system, messages):
        r = cli.chat.completions.create(model=endpoint, max_tokens=M.MAX_OUT,
                                        messages=[{"role": "system", "content": system}] + messages)
        tin = (r.usage.prompt_tokens or 0) if r.usage else 0
        tout = (r.usage.completion_tokens or 0) if r.usage else 0
        budget.add(model, tin, tout)
        return text_of(r.choices[0].message.content), tin, tout
    return call


def chains(budget, which=("sonnet",)):
    routes = routes_or_setup()
    cli = openai_client(ws())
    for key in which:
        if (RT.OUT / f"chain_db_{key}" / "summary.json").exists():
            print(f"chain_db_{key} done already, skipping")
            continue
        save_state(**{f"chain_{key}_start": now()})
        RT.chain(key, caller=endpoint_caller(cli, routes[key]["endpoint"], RT.MODELS[key], budget),
                 tag=f"db_{key}")
        save_state(**{f"chain_{key}_end": now()})


# ---------- step 3: ai_query batch on the SQL warehouse ----------

def batch(budget, which=("haiku",)):
    routes = routes_or_setup()
    w = ws()
    user = load_state().get("user") or short_user(w)
    schema = f"{CATALOG}.dev_{user}_bench"
    src = RT.OUT / "chain_db_sonnet"
    prompts = RT.jsonl(src / "prompts.jsonl")
    if len(prompts) != 60:
        sys.exit("Run the Sonnet chain first (chains step).")
    system = RT.system_prompt()
    table = f"{schema}.amc_rollup_prompts"
    sql(w, f"CREATE SCHEMA IF NOT EXISTS {schema}")
    sql(w, f"CREATE OR REPLACE TABLE {table} (k INT, through INT, prompt STRING)")
    # ai_query takes one string for a chat endpoint, so the system prompt goes first in it.
    for i in range(0, len(prompts), 10):
        values = ", ".join(f"({p['k']}, {p['through']}, {q(system + chr(10) * 2 + p['user'])})"
                           for p in prompts[i:i + 10])
        sql(w, f"INSERT INTO {table} VALUES {values}")
    base = OUT / "batch"
    base.mkdir(parents=True, exist_ok=True)
    for key in which:
        res_path = base / f"results_{key}.jsonl"
        if res_path.exists():
            print(f"{res_path.name} exists, skipping {key}")
            continue
        endpoint = routes[key]["endpoint"]
        start = now()
        t0 = time.time()
        rows = sql(w, f"""
            SELECT k, through, r.response AS answer, r.errorMessage AS error FROM (
              SELECT k, through, ai_query({q(endpoint)}, prompt,
                       modelParameters => named_struct('max_tokens', {M.MAX_OUT}),
                       failOnError => false) AS r
              FROM {table})
            ORDER BY k""")
        wall = time.time() - t0
        end = now()
        print(f"{key}: ai_query over {len(rows)} rows in {wall:.0f} s", flush=True)
        state = {"model": RT.MODELS[key], "endpoint": endpoint, "requests": len(rows),
                 "wall_seconds": round(wall, 1), "start": start, "end": end}
        (base / f"summary_{key}.json").write_text(json.dumps(state, indent=2))
        for k, through, answer, error in rows:
            k = int(k)
            with tempfile.TemporaryDirectory() as t:
                f = Path(t) / "f"
                shutil.copytree(src / "states" / f"{k:02d}", f)
                (f / AMC11.DRAFT).mkdir()
                (f / AMC11.DRAFT / AMC11.DELTA).write_text("\n".join(RT.delta_lines(answer)) + "\n",
                                                          encoding="utf-8")
                vok, errors, _ = AMC11.verify(f)
            RT.append(res_path, {"k": k, "through": int(through), "error": error, "verify_ok": vok,
                                 "errors": errors[:5], "ops": RT.delta_lines(answer),
                                 "answer_chars": len(answer or "")})
        # rough spend check until real tokens come from usage: prompt chars / 4, answer chars / 4
        tin = sum(len(system) + len(p["user"]) for p in prompts) // 4
        tout = sum(r["answer_chars"] for r in RT.jsonl(res_path)) // 4
        budget.add(RT.MODELS[key], tin, tout)


# ---------- step 4: judge ----------

def judge(budget):
    cli = RT.client()
    out = OUT / "judge.jsonl"
    done = {(r["arm"], r["n"]) for r in RT.jsonl(out)}
    for key in ("sonnet", "haiku"):
        for n in RT.CHECKS:
            p = RT.OUT / f"chain_db_{key}" / "snapshots" / f"n{n}.md"
            if not p.exists() or (f"chain_db_{key}", n) in done:
                continue
            data = RT.judge_one(cli, p.read_text(encoding="utf-8"), n)
            budget.add(RT.JUDGE_MODEL, *data["usage"])
            data.update(arm=f"chain_db_{key}", n=n)
            RT.append(out, data)
            right = sum(1 for r in data["rules"] if r.get("verdict") == "right")
            print(f"judge chain_db_{key} n={n}: {right}/{len(data['expected_rules'])} right", flush=True)


# ---------- step 5: real tokens and DBUs ----------

def usage():
    w = ws()
    s = load_state()
    start = s.get("chain_sonnet_start") or s.get("run_start")
    if not start:
        sys.exit("No run window recorded yet.")
    endpoints = [r["endpoint"] for r in s.get("routes", {}).values()]
    names = ", ".join(q(e) for e in endpoints)
    tok = sql(w, f"""
        SELECT e.endpoint_name, count(*) AS calls, sum(u.input_token_count), sum(u.output_token_count)
        FROM system.serving.endpoint_usage u
        JOIN system.serving.served_entities e ON u.served_entity_id = e.served_entity_id
        WHERE e.endpoint_name IN ({names}) AND u.request_time >= {q(start)}
        GROUP BY e.endpoint_name""")
    dbu = sql(w, f"""
        SELECT u.billing_origin_product, u.sku_name, sum(u.usage_quantity) AS dbu,
               sum(u.usage_quantity * p.pricing.default) AS usd
        FROM system.billing.usage u
        LEFT JOIN system.billing.list_prices p ON u.sku_name = p.sku_name
          AND u.usage_start_time >= p.price_start_time
          AND (p.price_end_time IS NULL OR u.usage_start_time < p.price_end_time)
        WHERE u.usage_start_time >= date_trunc('hour', {q(start)}::timestamp)
        GROUP BY ALL ORDER BY usd DESC""")
    data = {"window_start": start, "read_at": now(),
            "endpoint_tokens": [{"endpoint": a, "calls": int(b), "input_tokens": int(c or 0),
                                 "output_tokens": int(d or 0)} for a, b, c, d in tok],
            "billing": [{"product": a, "sku": b, "dbu": float(c or 0), "usd_list": float(d or 0)}
                        for a, b, c, d in dbu]}
    (OUT / "usage.json").write_text(json.dumps(data, indent=2))
    print(json.dumps(data, indent=2))
    print("Billing rows can lag by up to a few hours; run `usage` again later for final numbers.")


# ---------- step 6: report ----------

def chain_stats(key):
    d = RT.OUT / f"chain_db_{key}"
    rows = RT.jsonl(d / "log.jsonl")
    if not rows:
        return None
    summ = json.loads((d / "summary.json").read_text())
    per_k = {}
    for r in rows:
        per_k.setdefault(r["k"], []).append(r)
    secs = [sum(r["seconds"] for r in rs) for rs in per_k.values()]
    first = sum(1 for rs in per_k.values() if rs[0]["verify_ok"])
    tin = sum(r["input_tokens"] for r in rows)
    tout = sum(r["output_tokens"] for r in rows)
    model = RT.MODELS[key]
    return {"model": model, "rollups": len(per_k), "calls": len(rows), "promoted": summ["promoted"],
            "first_try_pass": first, "first_try_ci95": [round(x, 3) for x in RT.wilson(first, len(per_k))],
            "input_tokens": tin, "output_tokens": tout, "cost_usd": round(RT.cost(model, tin, tout), 4),
            "seconds_total": round(sum(secs), 1), "seconds_p50": round(RT.pct(secs, .5), 2),
            "seconds_p95": round(RT.pct(secs, .95), 2)}


def report():
    R = {"chains": {}, "batch": {}, "judge": {}, "usage": {}}
    for key in ("sonnet", "haiku"):
        c = chain_stats(key)
        if c:
            R["chains"][key] = c
    toks = {}
    if (OUT / "usage.json").exists():
        R["usage"] = json.loads((OUT / "usage.json").read_text())
        toks = {t["endpoint"]: t for t in R["usage"]["endpoint_tokens"]}
    routes = load_state().get("routes", {})
    for key in ("sonnet", "haiku"):
        rows = RT.jsonl(OUT / "batch" / f"results_{key}.jsonl")
        if not rows:
            continue
        summ = json.loads((OUT / "batch" / f"summary_{key}.json").read_text())
        okn = sum(1 for r in rows if r["verify_ok"])
        R["batch"][key] = {"model": RT.MODELS[key], "requests": len(rows),
                           "errors": sum(1 for r in rows if r["error"]), "verify_pass_one_try": okn,
                           "verify_pass_ci95": [round(x, 3) for x in RT.wilson(okn, len(rows))],
                           "wall_seconds": summ["wall_seconds"]}
    # fact-op overlap, Haiku batch vs Sonnet batch
    ops = {k: {r["k"]: r["ops"] for r in RT.jsonl(OUT / "batch" / f"results_{k}.jsonl")} for k in ("sonnet", "haiku")}
    if ops["sonnet"] and ops["haiku"]:
        def keyset(lines):
            s = set()
            for ln in lines:
                try:
                    o = json.loads(ln)
                except json.JSONDecodeError:
                    continue
                if o.get("op") in ("add", "update", "drop"):
                    s.add((o.get("op"), o.get("topic"), o.get("key")))
            return s
        inter = union = 0
        for k, a in ops["sonnet"].items():
            x, y = keyset(a), keyset(ops["haiku"].get(k, []))
            inter, union = inter + len(x & y), union + len(x | y)
        R["batch"]["haiku_vs_sonnet_fact_op_overlap"] = round(inter / union, 3) if union else None
    # judge
    outcome = {}
    for d in RT.jsonl(OUT / "judge.jsonl"):
        verdicts = {r["rule"]: r.get("verdict") for r in d["rules"]}
        arm = R["judge"].setdefault(d["arm"], {"right": 0, "stale": 0, "missing": 0, "cells": 0,
                                                "decoys": 0, "decoys_adopted": 0})
        for rule in d["expected_rules"]:
            v = verdicts.get(rule, "missing")
            v = v if v in ("right", "stale", "missing") else "missing"
            arm[v] += 1
            arm["cells"] += 1
            outcome[(d["arm"], d["n"], rule)] = v == "right"
        arm["decoys"] += len(d.get("decoys", []))
        arm["decoys_adopted"] += sum(1 for x in d.get("decoys", []) if x.get("adopted"))
    for a in R["judge"].values():
        a["right_rate"] = round(a["right"] / a["cells"], 3) if a["cells"] else None
        a["right_ci95"] = [round(x, 3) for x in RT.wilson(a["right"], a["cells"])]
    pairs = [(v, outcome[("chain_db_haiku", n, r)]) for (arm, n, r), v in outcome.items()
             if arm == "chain_db_sonnet" and ("chain_db_haiku", n, r) in outcome]
    if pairs:
        b, c, p = RT.mcnemar(pairs)
        R["mcnemar_sonnet_vs_haiku"] = {"pairs": len(pairs), "sonnet_only_right": b,
                                        "haiku_only_right": c, "p_value": round(p, 4)}

    # costs per 60 roll-ups, from real endpoint tokens when present
    def batch_tokens(key):
        ep = routes.get(key, {}).get("endpoint")
        c = R["chains"].get(key, {})
        t = toks.get(ep)
        if t:  # endpoint total minus the chain's own calls (and the probe) = the ai_query batch
            return max(0, t["input_tokens"] - c.get("input_tokens", 0)), max(0, t["output_tokens"] - c.get("output_tokens", 0)), "measured"
        return None, None, "pending"
    for key in ("sonnet", "haiku"):
        if key in R["batch"]:
            tin, tout, src = batch_tokens(key)
            R["batch"][key]["tokens_source"] = src
            if tin is not None:
                m = RT.MODELS[key]
                R["batch"][key].update(input_tokens=tin, output_tokens=tout,
                                       cost_usd=round(RT.cost(m, tin, tout), 4))
    S, H = R["chains"].get("sonnet"), R["chains"].get("haiku")
    BS, BH = R["batch"].get("sonnet"), R["batch"].get("haiku")
    imp = {}
    if S and H:
        imp["cost_x_haiku_vs_sonnet_chain"] = round(S["cost_usd"] / H["cost_usd"], 1) if H["cost_usd"] else None
        imp["speed_x_haiku_vs_sonnet_chain"] = round(S["seconds_total"] / H["seconds_total"], 2) if H["seconds_total"] else None
    if S and BH:
        imp["wall_x_sonnet_chain_vs_haiku_ai_query"] = round(S["seconds_total"] / BH["wall_seconds"], 1) if BH["wall_seconds"] else None
        if BH.get("cost_usd"):
            imp["cost_x_sonnet_chain_vs_haiku_ai_query"] = round(S["cost_usd"] / BH["cost_usd"], 1)
    if S and BS:
        imp["wall_x_sonnet_chain_vs_sonnet_ai_query"] = round(S["seconds_total"] / BS["wall_seconds"], 1) if BS["wall_seconds"] else None
    R["improvement"] = imp
    (OUT / "report.json").write_text(json.dumps(R, indent=2))

    md = ["# Roll-up test on Databricks: statistics of improvement", "",
          "600 notes, 60 roll-ups, AMC v1.1 delta prompt. Every model call went through Databricks "
          "Model Serving. Before = Sonnet 5.5, one roll-up at a time. After = Haiku 5.5, and all 60 "
          "roll-ups in one ai_query statement on a serverless SQL warehouse. Claude cost at list "
          "price: Sonnet 5.5 $2 in / $10 out, Haiku 5.5 $0.10 / $0.50 per million tokens. "
          "Databricks has no per-token discount for ai_query; the gain there is time.", "",
          "## Headline", ""]
    labels = {"cost_x_haiku_vs_sonnet_chain": "Claude cost, Sonnet chain / Haiku chain",
              "speed_x_haiku_vs_sonnet_chain": "Model time, Sonnet chain / Haiku chain",
              "wall_x_sonnet_chain_vs_haiku_ai_query": "Wall time, Sonnet chain / Haiku ai_query batch",
              "cost_x_sonnet_chain_vs_haiku_ai_query": "Claude cost, Sonnet chain / Haiku ai_query batch",
              "wall_x_sonnet_chain_vs_sonnet_ai_query": "Wall time, Sonnet chain / Sonnet ai_query batch"}
    for k, v in imp.items():
        if v is not None:
            md.append(f"- {labels[k]}: **{v}x**")
    md += ["", "## Chains through serving endpoints (verify, retry up to 3 tries)", "",
           "| Model | Roll-ups | Promoted | First-try pass (95% CI) | Calls | Input tok | Output tok | Claude cost | Time | p50 / p95 per roll-up |",
           "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    for c in R["chains"].values():
        md.append(f"| {c['model']} | {c['rollups']} | {c['promoted']} | {c['first_try_pass']} "
                  f"({c['first_try_ci95'][0]:.0%} to {c['first_try_ci95'][1]:.0%}) | {c['calls']} | "
                  f"{c['input_tokens']:,} | {c['output_tokens']:,} | ${c['cost_usd']:.3f} | "
                  f"{c['seconds_total']:.0f} s | {c['seconds_p50']:.1f} / {c['seconds_p95']:.1f} s |")
    md += ["", "## ai_query batch (the 60 Sonnet-chain prompts in one statement, one try each)", "",
           "| Model | Rows | Errors | Verify pass (95% CI) | Wall time | Claude cost |",
           "| --- | --- | --- | --- | --- | --- |"]
    for key in ("sonnet", "haiku"):
        if key in R["batch"]:
            b = R["batch"][key]
            cost_s = f"${b['cost_usd']:.3f}" if "cost_usd" in b else "pending usage"
            md.append(f"| {b['model']} | {b['requests']} | {b['errors']} | {b['verify_pass_one_try']} "
                      f"({b['verify_pass_ci95'][0]:.0%} to {b['verify_pass_ci95'][1]:.0%}) | "
                      f"{b['wall_seconds']:.0f} s | {cost_s} |")
    if R["batch"].get("haiku_vs_sonnet_fact_op_overlap") is not None:
        md += ["", f"Haiku and Sonnet chose the same fact ops (op, topic, key) "
                   f"{R['batch']['haiku_vs_sonnet_fact_op_overlap']:.0%} of the time (Jaccard)."]
    md += ["", "## Memory quality (Sonnet 5.5 judge vs the timeline's decision notes)", "",
           "| Arm | Rule checks | Right | Stale | Missing | Right rate (95% CI) | Decoys adopted |",
           "| --- | --- | --- | --- | --- | --- | --- |"]
    for name, a in R["judge"].items():
        md.append(f"| {name} | {a['cells']} | {a['right']} | {a['stale']} | {a['missing']} | "
                  f"{a['right_rate']:.0%} ({a['right_ci95'][0]:.0%} to {a['right_ci95'][1]:.0%}) | "
                  f"{a['decoys_adopted']} of {a['decoys']} |")
    if "mcnemar_sonnet_vs_haiku" in R:
        m = R["mcnemar_sonnet_vs_haiku"]
        md += ["", f"Paired test ({m['pairs']} rule checks): Sonnet right where Haiku was not "
                   f"{m['sonnet_only_right']}, the other way {m['haiku_only_right']}, exact McNemar "
                   f"p = {m['p_value']}."]
    if R["usage"]:
        md += ["", "## Databricks spend in the run window (system.billing, list price)", "",
               "| Product | SKU | DBU | USD |", "| --- | --- | --- | --- |"]
        for b in R["usage"]["billing"]:
            md.append(f"| {b['product']} | {b['sku']} | {b['dbu']:.3f} | ${b['usd_list']:.2f} |")
        md += ["", f"Read at {R['usage']['read_at']}. Window starts {R['usage']['window_start']} "
                   "(billing is hourly, so the first hour may hold other work)."]
    (OUT / "report.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("step", choices=["all", "probe", "chains", "batch", "judge", "usage", "report"])
    ap.add_argument("--with-haiku-chain", action="store_true")
    ap.add_argument("--with-sonnet-batch", action="store_true")
    ap.add_argument("--cap", type=float, default=10.0, help="stop when Claude spend passes this (USD)")
    a = ap.parse_args()
    budget = Budget(a.cap)
    cw = ("sonnet", "haiku") if a.with_haiku_chain else ("sonnet",)
    bw = ("sonnet", "haiku") if a.with_sonnet_batch else ("haiku",)
    if a.step == "all":
        save_state(run_start=load_state().get("run_start") or now())
        t0 = time.time()
        routes_or_setup()
        chains(budget, cw)
        batch(budget, bw)
        judge(budget)
        save_state(run_end=now(), run_minutes=round((time.time() - t0) / 60, 1))
        usage()
        report()
        print(f"\nClaude spend (list price, running estimate): ${budget.spent:.2f}")
    elif a.step == "probe":
        probe()
    elif a.step == "chains":
        chains(budget, cw)
    elif a.step == "batch":
        batch(budget, bw)
    elif a.step == "judge":
        judge(budget)
    elif a.step == "usage":
        usage()
    else:
        report()


if __name__ == "__main__":
    main()
