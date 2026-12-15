"""Summarise test-split runs: accuracy with a bootstrap CI, consistency, latency, tokens, cost.

python -m eval.stats [--split test] [--out results/test_summary.md]

Picks the newest results/raw file per (arm, endpoint) for the split that has every
question x every repeat. Grading is already in each row (eval.grade.same_result via
run_arms / run_genie).
"""
import argparse
import glob
import json
import os
import random
from collections import defaultdict

# $ per million tokens (input, output).
PRICES = {
    # Anthropic list price, Claude Sonnet 5.5.
    "dev_blanskiy_icm-claude-sonnet-5-5": (2.00, 10.00, "Anthropic list price"),
    # Databricks pay-per-token: 2.143 / 8.571 DBU per M tokens at the base $0.07/DBU.
    # Estimate: system.billing tables were not yet synced in this workspace.
    "databricks-gpt-oss-120b": (0.15, 0.60, "estimate: published DBU rate x $0.07/DBU"),
}
STALL_S = 600
LABEL = {"dev_blanskiy_icm-claude-sonnet-5-5": "Claude Sonnet 5.5", "databricks-gpt-oss-120b": "gpt-oss-120b"}


def load_runs(split):
    runs = {}
    for f in sorted(glob.glob(f"results/raw/*-{split}-*.jsonl"), key=os.path.getmtime):
        rows = [json.loads(line) for line in open(f, encoding="utf-8")]
        if not rows:
            continue
        key = (rows[0]["arm"], rows[0].get("endpoint") or "genie")
        if key not in runs or len(rows) >= len(runs[key][1]):
            runs[key] = (f, rows)  # newest of the largest runs wins (skips smoke runs)
    return runs


def bootstrap_ci(per_q, n=10000, seed=7):
    """95% CI of mean accuracy, resampling questions (each question = mean over its repeats)."""
    rnd = random.Random(seed)
    vals = list(per_q.values())
    means = sorted(sum(rnd.choice(vals) for _ in vals) / len(vals) for _ in range(n))
    return means[int(0.025 * n)], means[int(0.975 * n) - 1]


def p95(xs):
    xs = sorted(xs)
    return xs[min(len(xs) - 1, int(round(0.95 * (len(xs) - 1))))]


def summarise(key, rows):
    arm, endpoint = key
    if "icm-claude-sonnet-5-5" in str(endpoint):  # anyone's dev_<user>_ endpoint name
        endpoint = "dev_blanskiy_icm-claude-sonnet-5-5"
    by_q = defaultdict(list)
    for r in rows:
        by_q[r["id"]].append(bool(r["correct"]))
    per_q = {q: sum(v) / len(v) for q, v in by_q.items()}
    n = len(rows)
    acc = sum(r["correct"] for r in rows) / n
    lo, hi = bootstrap_ci(per_q)
    consistent = sum(len(set(v)) == 1 for v in by_q.values()) / len(by_q)
    # Rows over STALL_S are wall-clock stalls (the runner's PC slept or went offline
    # mid-call), not latency: left out of the seconds figures, graded as usual.
    secs = [r["seconds"] for r in rows if r["seconds"] <= STALL_S] or [r["seconds"] for r in rows]
    pt = [r["prompt_tokens"] for r in rows if r["prompt_tokens"] is not None]
    ct = [r["completion_tokens"] for r in rows if r["completion_tokens"] is not None]
    out = {
        "arm": arm, "model": LABEL.get(endpoint, "Genie (managed)"), "questions": len(by_q),
        "repeats": max(len(v) for v in by_q.values()), "rows": n, "accuracy": acc,
        "ci_lo": lo, "ci_hi": hi, "consistency": consistent,
        "avg_s": sum(secs) / len(secs), "p95_s": p95(secs), "stalls": n - len(secs),
        "avg_prompt": sum(pt) / len(pt) if pt else None,
        "avg_completion": sum(ct) / len(ct) if ct else None,
        "avg_calls": sum(r["calls"] or 0 for r in rows) / n,
        "always_wrong": sorted(q for q, v in by_q.items() if not any(v)),
        "flaky": sorted(q for q, v in by_q.items() if len(set(v)) > 1),
        "errors": sum(1 for r in rows if r.get("error")),
    }
    if endpoint in PRICES and pt:
        pin, pout, src = PRICES[endpoint]
        cost = (sum(pt) * pin + sum(ct) * pout) / 1e6
        out.update(cost=cost, usd_per_q=cost / n,
                   usd_per_correct=cost / max(1, sum(r["correct"] for r in rows)), price_src=src)
    return out


def table(stats):
    lines = ["| Arm | Model | Accuracy (95% CI) | Consistency | Avg s | p95 s | Avg tokens (prompt+completion) | Avg calls | $/question | $/correct |",
             "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    for s in stats:
        tok = (f"{s['avg_prompt']:,.0f} + {s['avg_completion']:,.0f}" if s["avg_prompt"] is not None else "n/a")
        usd_q = f"${s['usd_per_q']:.4f}" if "usd_per_q" in s else "n/a"
        usd_c = f"${s['usd_per_correct']:.4f}" if "usd_per_correct" in s else "n/a"
        lines.append(f"| {s['arm']} | {s['model']} | {s['accuracy']:.1%} ({s['ci_lo']:.1%}-{s['ci_hi']:.1%}) | "
                     f"{s['consistency']:.0%} | {s['avg_s']:.1f} | {s['p95_s']:.1f} | {tok} | {s['avg_calls']:.2f} | {usd_q} | {usd_c} |")
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--split", default="test")
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    order = ["mono", "rag", "icm", "g1", "g2"]
    runs = load_runs(a.split)
    stats = [summarise(k, rows) for k, (f, rows) in sorted(
        runs.items(), key=lambda kv: (order.index(kv[0][0]) if kv[0][0] in order else 9, kv[0][1]))]
    md = [f"# {a.split} split summary", "", table(stats), "",
          "Accuracy CI: 10,000 bootstrap resamples over questions (each question's score is the mean of its repeats).",
          "Consistency: share of questions where both repeats got the same grade.",
          f"Seconds: rows over {STALL_S}s are left out (the runner PC slept mid-call; 1 row each in 4 runs, see 'stalls').",
          "Prices: Claude at Anthropic list price ($2 / $10 per M tokens); gpt-oss-120b estimated from the published",
          "pay-per-token DBU rate (2.143 / 8.571 DBU per M tokens) at $0.07/DBU. Genie: no token data (warehouse cost not included).", ""]
    for s in stats:
        md.append(f"- **{s['arm']} / {s['model']}**: always wrong {', '.join(s['always_wrong']) or 'none'}; "
                  f"flaky {', '.join(s['flaky']) or 'none'}; rows with errors {s['errors']}; stalls {s['stalls']}"
                  + (f"; total ${s['cost']:.2f}" if "cost" in s else ""))
    text = "\n".join(md) + "\n"
    print(text)
    if a.out:
        open(a.out, "w", encoding="utf-8").write(text)
        json.dump(stats, open(a.out.replace(".md", ".json"), "w"), indent=2)


if __name__ == "__main__":
    main()
