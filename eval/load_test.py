"""H4 load test: N concurrent users asking test-split questions of one arm.

python -m eval.load_test --arm mono|icm|g1|g2 --users 1|5|10 [--max-seconds 120] [--max-questions 20]

Each user is a thread that takes the next question (test split, seeded shuffle, cycled)
until --max-questions have started or --max-seconds have passed, whichever is first.
Every answer is graded as in the test run. Writes results/raw/load-{arm}-u{N}-{stamp}.jsonl
and prints one JSON summary line: throughput (correct answers per minute of wall clock),
error rate, 429 counts, p50/p95 latency.

429s are counted at the HTTP level, so retries hidden inside the clients still show:
- code arms: an httpx response hook on the OpenAI client (which keeps its default retries);
- Genie: the databricks SDK's "Retrying: ..." debug log (it retries 429/503 on its own),
  plus ask_genie's own retries, which show up as errors only when all 3 fail.
"""

import argparse
import json
import logging
import random
import threading
import time
from datetime import datetime, timezone

import mlflow
from openai import DefaultHttpxClient, OpenAI

from agents.baseline_mono import agent as mono
from agents.common import ROOT, Env
from agents.icm_staged import agent as icm
from eval.grade import same_result
from eval.run_arms import load
from settings import experiment

CODE = {"mono": mono, "icm": icm}
GENIE = {"g1": "g1_hand_built", "g2": "g2_icm_built"}
ENDPOINT = "dev_blanskiy_icm-claude-sonnet-5-5"


class Counter:
    def __init__(self):
        self.lock = threading.Lock()
        self.n = {}

    def add(self, key):
        with self.lock:
            self.n[key] = self.n.get(key, 0) + 1


HTTP = Counter()


class RetryLog(logging.Handler):
    def emit(self, record):
        msg = record.getMessage()
        if msg.startswith("Retrying"):
            HTTP.add("sdk_retries")
            if "429" in msg or "Too Many" in msg or "rate" in msg.lower():
                HTTP.add("http_429")


def code_env():
    env = Env(ENDPOINT)
    token = env.w.config.authenticate()["Authorization"].removeprefix("Bearer ")

    def hook(response):
        HTTP.add("http_calls")
        if response.status_code == 429:
            HTTP.add("http_429")

    env.client = OpenAI(base_url=f"{env.w.config.host}/serving-endpoints", api_key=token,
                        http_client=DefaultHttpxClient(event_hooks={"response": [hook]}))
    return env


def pct(xs, p):
    xs = sorted(xs)
    return xs[min(len(xs) - 1, int(round(p * (len(xs) - 1))))] if xs else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--arm", required=True, choices=list(CODE) + list(GENIE))
    ap.add_argument("--users", type=int, required=True)
    ap.add_argument("--max-seconds", type=float, default=120)
    ap.add_argument("--max-questions", type=int, default=20)
    ap.add_argument("--seed", type=int, default=4)
    a = ap.parse_args()

    log = logging.getLogger("databricks.sdk")
    log.setLevel(logging.DEBUG)
    log.addHandler(RetryLog())
    log.propagate = False

    mlflow.set_tracking_uri("databricks")
    mlflow.set_experiment(experiment())
    qs, gold = load("test", set())
    random.Random(a.seed).shuffle(qs)

    if a.arm in GENIE:
        from eval.run_genie import ask_genie
        space_id = json.loads((ROOT / "genie" / "spaces.json").read_text())[GENIE[a.arm]]["space_id"]
        sql_env = Env(endpoint=None)
    else:
        mlflow.openai.autolog()

    lock = threading.Lock()
    state = {"next": 0}
    rows = []
    t0 = time.time()

    def take():
        with lock:
            i = state["next"]
            if i >= a.max_questions or time.time() - t0 >= a.max_seconds:
                return None
            state["next"] += 1
            return i

    def user(uid):
        env = code_env() if a.arm in CODE else sql_env
        while (i := take()) is not None:
            q = qs[i % len(qs)]
            start = time.time()
            error = None
            try:
                if a.arm in CODE:
                    final, usage = CODE[a.arm].answer(env, q["question"])
                    sql = final.get("sql")
                else:
                    sql, _, error = ask_genie(env.w, space_id, q["question"])
                    usage = None
            except Exception as exc:
                sql, usage, error = None, None, repr(exc)[:300]
            secs = time.time() - start
            got = env.run_sql(sql, max_rows=10000) if sql else {"error": error or "no sql"}
            correct = "rows" in got and same_result(got["rows"], gold[q["id"]]["rows"])
            with lock:
                rows.append({"user": uid, "id": q["id"], "start": round(start - t0, 2),
                             "end": round(time.time() - t0, 2), "seconds": round(secs, 2),
                             "correct": correct, "error": error or got.get("error"),
                             "is_429": bool(error and ("429" in error or "RateLimit" in error)),
                             "calls": usage.calls if usage else None,
                             "prompt_tokens": usage.prompt_tokens if usage else None,
                             "completion_tokens": usage.completion_tokens if usage else None})

    threads = [threading.Thread(target=user, args=(u,)) for u in range(a.users)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    wall = max(r["end"] for r in rows)

    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S")
    out = ROOT / "results" / "raw" / f"load-{a.arm}-u{a.users}-{stamp}.jsonl"
    out.write_text("\n".join(json.dumps(r) for r in rows) + "\n", encoding="utf-8")
    secs = [r["seconds"] for r in rows]
    pt = sum(r["prompt_tokens"] or 0 for r in rows)
    ct = sum(r["completion_tokens"] or 0 for r in rows)
    summary = {
        "arm": a.arm, "users": a.users, "questions": len(rows), "wall_s": round(wall, 1),
        "correct": sum(r["correct"] for r in rows),
        "throughput_correct_per_min": round(sum(r["correct"] for r in rows) / wall * 60, 2),
        "error_rate": round(sum(1 for r in rows if r["error"]) / len(rows), 3),
        "final_429": sum(r["is_429"] for r in rows),
        "http_429": HTTP.n.get("http_429", 0), "http_calls": HTTP.n.get("http_calls"),
        "sdk_retries": HTTP.n.get("sdk_retries", 0),
        "p50_s": round(pct(secs, 0.5), 1), "p95_s": round(pct(secs, 0.95), 1),
        "usd": round(pt * 2e-6 + ct * 10e-6, 3), "file": out.name,
    }
    print("SUMMARY " + json.dumps(summary))


if __name__ == "__main__":
    main()
