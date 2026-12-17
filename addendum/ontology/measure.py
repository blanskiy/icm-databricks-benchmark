"""Addendum D: does an ontology generated from Git reach Genie One?

    python -m addendum.ontology.measure retrieval --tag before|after
    python -m addendum.ontology.measure genie --tag before|after [--ids dev-01,dev-03]

retrieval: asks the Unity Ontology MCP tool `ontology_search` one question per concept and
           records whether the generated Page comes back (and at what rank).
genie:     asks Genie One (MCP tool `genie_ask`) the 15 dev questions, takes the rows it
           returns and grades them against gold with eval.grade.same_result.

Both talk to the Genie One MCP server as the signed-in CLI user. Raw output goes to
results/raw/ontology-<command>-<tag>-<time>.jsonl and a one-line summary is printed.
"""

from __future__ import annotations

import argparse
import asyncio
import json
import time
from datetime import datetime, timezone
from pathlib import Path

from eval.grade import same_result

ROOT = Path(__file__).resolve().parents[2]

# One question per concept, in the words a business person would use. The page title is the
# Page we expect the ontology to return.
CONCEPT_QUESTIONS = [
    ("How do we define net revenue?", "Net revenue"),
    ("What counts as gross revenue?", "Gross revenue"),
    ("How is the number of orders counted?", "Order count"),
    ("When does our fiscal year start?", "Fiscal year"),
    ("What is gross margin?", "Gross margin"),
    ("How is AOV calculated?", "Average order value"),
    ("What is the returns rate?", "Return rate"),
    ("What is an open order?", "Active orders"),
    ("How do we measure on time delivery?", "On-time rate"),
    ("Which regions are in EMEA?", "Region group"),
    ("What is a priority account?", "Priority account"),
    ("Which shipping modes are express?", "Shipping class"),
    ("Can I trust return numbers for 1997?", "TPC-H sample data"),
    ("Who owns the definition of a metric?", "Who owns a business rule"),
    ("How should I round money in an answer?", "Answer rules"),
]


def server_url(w) -> str:
    return f"{w.config.host.rstrip('/')}/ai-gateway/mcp-services/system.ai.genie_one_mcp" \
           f"?o={w.get_workspace_id()}"


async def with_session(fn):
    from databricks.sdk import WorkspaceClient
    from mcp import ClientSession
    from mcp.client.streamable_http import streamablehttp_client

    w = WorkspaceClient()
    headers = w.config.authenticate()
    async with streamablehttp_client(server_url(w), headers=headers) as (r, wr, _):
        async with ClientSession(r, wr) as s:
            await s.initialize()
            return await fn(s)


def content(res) -> dict:
    if getattr(res, "structuredContent", None):
        return res.structuredContent
    text = " ".join(getattr(c, "text", "") for c in res.content or [])
    try:
        return json.loads(text)
    except ValueError:
        return {"text": text}


def titles_in(found: dict) -> list[str]:
    """Page titles in an ontology_search result, best first, whatever the exact shape."""
    out = []

    def walk(x):
        if isinstance(x, dict):
            for k in ("title", "display_name", "name"):
                if isinstance(x.get(k), str) and not x[k].startswith("pages/"):
                    out.append(x[k])
                    break
            for v in x.values():
                walk(v)
        elif isinstance(x, list):
            for v in x:
                walk(v)

    walk(found)
    return list(dict.fromkeys(out))


async def retrieval(s, tag, rec):
    tools = {t.name for t in (await s.list_tools()).tools}
    if "ontology_search" not in tools:
        raise SystemExit(f"ontology_search not offered; tools: {sorted(tools)}")
    hits = 0
    for q, want in CONCEPT_QUESTIONS:
        res = content(await s.call_tool("ontology_search", {"query": q}))
        titles = titles_in(res)
        rank = next((i + 1 for i, t in enumerate(titles) if t.lower() == want.lower()), None)
        hits += rank is not None
        rec({"question": q, "want": want, "rank": rank, "titles": titles[:10], "raw": res})
        print(f"{'HIT ' if rank else 'miss'} {want:28} rank={rank}")
    print(f"retrieval {tag}: {hits}/{len(CONCEPT_QUESTIONS)} concepts returned their Page")


def rows_of(result: dict) -> list[list]:
    for k in ("data_array", "rows"):
        if isinstance(result.get(k), list):
            return result[k]
    for v in result.values():
        if isinstance(v, dict):
            r = rows_of(v)
            if r:
                return r
    return []


async def genie(s, tag, rec, ids):
    qs = [json.loads(x) for x in (ROOT / "eval/datasets/questions.jsonl").read_text().splitlines()]
    gold = {g["id"]: g for g in map(json.loads, (ROOT / "eval/datasets/gold_results.jsonl")
                                    .read_text().splitlines())}
    qs = [q for q in qs if q["split"] == "dev" and (not ids or q["id"] in ids)]
    ok = 0
    for q in qs:
        t0 = time.time()
        st = content(await s.call_tool("genie_ask", {"question": q["question"]}))
        while st.get("status") not in ("COMPLETED", "FAILED", "CANCELLED", "completed", "failed"):
            await asyncio.sleep(3)
            st = content(await s.call_tool("genie_poll_response", {
                "conversation_id": st["conversation_id"], "response_id": st["response_id"]}))
            if time.time() - t0 > 300:
                break
        correct, got = False, []
        for item in st.get("query_items") or []:
            res = content(await s.call_tool("genie_get_query_result", {
                "conversation_id": st["conversation_id"], "response_id": st["response_id"],
                "item_id": item["item_id"]}))
            got = rows_of(res)
            if same_result(got, gold[q["id"]]["rows"]):
                correct = True
                break
        ok += correct
        rec({"id": q["id"], "correct": correct, "seconds": round(time.time() - t0, 1),
             "rows": got[:20], "final": st})
        print(f"{q['id']} {'OK ' if correct else 'BAD'} {time.time() - t0:5.1f}s")
    print(f"genie one {tag}: {ok}/{len(qs)} correct")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("command", choices=["retrieval", "genie"])
    ap.add_argument("--tag", required=True)
    ap.add_argument("--ids", default="")
    a = ap.parse_args()
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S")
    out = ROOT / "results" / "raw" / f"ontology-{a.command}-{a.tag}-{stamp}.jsonl"
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8") as f:
        def rec(x):
            f.write(json.dumps(x, default=str) + "\n")
        ids = set(filter(None, a.ids.split(",")))
        fn = (lambda s: retrieval(s, a.tag, rec)) if a.command == "retrieval" else \
            (lambda s: genie(s, a.tag, rec, ids))
        asyncio.run(with_session(fn))
    print(f"raw: {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
