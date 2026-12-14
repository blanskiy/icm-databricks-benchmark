"""Arm B, RAG: one agent, rule chunks retrieved by embedding similarity per question.

Chunks: each section of the reference files, and each row of the metrics table with its header.
Embeddings come from a Databricks embedding endpoint; the index is built in memory once per run
(a Vector Search endpoint would add a fixed hourly cost for 30-odd chunks).
"""

import math
import re

import mlflow

from agents.common import FINAL_FORMAT, Usage, parse_final, ref, tool_loop

EMBED_ENDPOINT = "databricks-gte-large-en"
TOP_K = 8  # round 1: was 5; dev misses lacked the net-revenue and fiscal-year chunks
EMBED_BATCH = 8  # the pay-per-token endpoint answers 429 for a batch of 17 inputs


def chunks():
    out = []
    for name in ("metrics.md", "rules.md", "schema.md"):
        text = ref(name)
        for sec in re.split(r"\n(?=## )", text):
            lines = sec.strip().splitlines()
            table = [ln for ln in lines if ln.startswith("|")]
            if name == "metrics.md" and len(table) > 2:
                head = "\n".join(table[:2])
                out += [f"{head}\n{row}" for row in table[2:]]
                rest = "\n".join(ln for ln in lines if not ln.startswith("|")).strip()
                if rest:
                    out.append(rest)
            else:
                out.append(sec.strip())
    return [c for c in out if c]


def _norm(text):
    """Lower case, words only, crude singular: 'Priority accounts' -> 'priority account'."""
    words = re.findall(r"[a-z0-9]+", text.lower())
    return " ".join(w[:-1] if len(w) > 3 and w.endswith("s") and not w.endswith("ss") else w
                    for w in words)


def _is_metric_row(chunk):
    return chunk.startswith("| Metric |")


def _names(chunk):
    """Names a question can use for this chunk."""
    names = []
    if _is_metric_row(chunk):
        cell = chunk.splitlines()[2].strip("|").split("|")[0].strip()
        names += [cell, re.sub(r"\(.*?\)", "", cell)] + re.findall(r"\((.*?)\)", cell)
    names += re.findall(r"^#+ (.+)$", chunk, re.M)
    names += re.findall(r"\*\*([^*]{1,40}):\*\*", chunk)
    return {n for n in (_norm(x) for x in names) if n}


def _cos(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    return dot / (math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b)) or 1)


class Index:
    def __init__(self, env):
        self.env = env
        self.chunks = chunks()
        self.vecs = self._embed(self.chunks)

    def _embed(self, texts):
        vecs = []
        for i in range(0, len(texts), EMBED_BATCH):
            resp = self.env.client.embeddings.create(model=EMBED_ENDPOINT, input=texts[i:i + EMBED_BATCH])
            vecs += [d.embedding for d in resp.data]
        return vecs

    @mlflow.trace(span_type="RETRIEVER")
    def search(self, question, k=TOP_K):
        """Hybrid: top-k by embedding, plus every chunk whose name appears in the question.

        A chunk's names are its metric name (first cell of a metrics row) or its rule
        headings (## heading, **Label:** rule labels). One hop: a metric row whose own
        text names another metric pulls that metric's row in too (gross margin and AOV
        are defined from net revenue). Same normalization on both sides.
        """
        q = self._embed([question])[0]
        ranked = sorted(zip(self.chunks, self.vecs), key=lambda cv: -_cos(q, cv[1]))
        picked = [c for c, _ in ranked[:k]]
        qn = f" {_norm(question)} "
        named = [c for c in self.chunks if any(f" {n} " in qn for n in _names(c))]
        for c in list(named):
            body = f" {_norm(c)} "
            named += [m for m in self.chunks if _is_metric_row(m) and m is not c
                      and any(f" {n} " in body for n in _names(m))]
        for c in named:
            if c not in picked:
                picked.append(c)
        return picked


_INDEX = {}


@mlflow.trace(name="arm_b_rag")
def answer(env, question):
    if env.endpoint not in _INDEX:
        _INDEX[env.endpoint] = Index(env)
    context = "\n\n---\n\n".join(_INDEX[env.endpoint].search(question))
    system = (
        "You are a data analyst. Answer business questions about the TPC-H data in samples.tpch "
        "with one correct SQL query. Use the run_sql tool to check your query.\n\n"
        "Relevant business definitions and rules:\n\n" + context + "\n\n" + FINAL_FORMAT
    )
    usage = Usage()
    messages = [{"role": "system", "content": system}, {"role": "user", "content": question}]
    final = parse_final(tool_loop(env, messages, usage))
    return final, usage
