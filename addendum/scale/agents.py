"""Addendum A: the three arms over the ~40k-token reference (addendum/scale/reference/).

Same client, SQL tool, limits and final format as the locked arms (agents/common.py).
- mono_scale: every reference file in the system prompt, optionally with Anthropic prompt
  caching (cache_control on the big system block) when the endpoint passes it through.
- rag_scale: the locked rag arm's hybrid retrieval (top 8 by embedding + chunks named in the
  question + one metric hop), over chunks of all files.
- icm_scale: plan -> build -> review with routing: 01_plan reads only index.md and names at
  most 3 files; build and review load only those plus rules.md (and schema.md for build).
"""

import json
import re
from pathlib import Path

import mlflow

from agents.baseline_rag.agent import (
    EMBED_BATCH,
    EMBED_ENDPOINT,
    TOP_K,
    _cos,
    _is_metric_row,
    _names,
    _norm,
)
from agents.common import FINAL_FORMAT, Usage, parse_final, text_of, tool_loop

HERE = Path(__file__).resolve().parent
SREF = HERE / "reference"
SICM = HERE / "icm"
CACHE = {"on": False}  # set by the runner after the pass-through check


def sref(name):
    return (SREF / name).read_text(encoding="utf-8")


def all_files():
    names = sorted(p.name for p in SREF.glob("*.md"))
    core = ["index.md", "metrics.md", "rules.md", "schema.md"]
    return core + [n for n in names if n not in core]


class ScaleUsage(Usage):
    """Usage plus prompt-cache counters, read from whatever fields the endpoint returns."""

    def __init__(self):
        super().__init__()
        self.cached_tokens = 0
        self.cache_write_tokens = 0

    def add(self, resp):
        super().add(resp)
        u = resp.usage.model_dump() if resp.usage else {}
        details = u.get("prompt_tokens_details") or {}
        self.cached_tokens += (details.get("cached_tokens") or u.get("cache_read_input_tokens") or 0)
        self.cache_write_tokens += (details.get("cache_creation_tokens")
                                    or u.get("cache_creation_input_tokens") or 0)


HEADER = ("You are a data analyst. Answer business questions about the TPC-H data in samples.tpch "
          "with one correct SQL query. Use the run_sql tool to check your query.\n\n")

# --- mono_scale ---------------------------------------------------------------------------

def mono_system():
    body = HEADER + "Reference files:\n\n" + "\n\n".join(f"# reference/{n}\n{sref(n)}" for n in all_files())
    if CACHE["on"]:
        return [{"type": "text", "text": body, "cache_control": {"type": "ephemeral"}},
                {"type": "text", "text": FINAL_FORMAT}]
    return body + "\n\n" + FINAL_FORMAT


@mlflow.trace(name="scale_mono")
def mono_answer(env, question):
    usage = ScaleUsage()
    messages = [{"role": "system", "content": mono_system()}, {"role": "user", "content": question}]
    return parse_final(tool_loop(env, messages, usage)), usage


# --- rag_scale ----------------------------------------------------------------------------

def chunks():
    """Sections (## and ###) of every file; metrics table rows with their header; pieces of
    ~1500 characters for long sections such as the glossary."""
    out = []
    for name in all_files():
        if name == "index.md":
            continue
        for sec in re.split(r"\n(?=#{2,3} )", sref(name)):
            lines = sec.strip().splitlines()
            table = [ln for ln in lines if ln.startswith("|")]
            if name == "metrics.md" and len(table) > 2:
                head = "\n".join(table[:2])
                out += [f"{head}\n{row}" for row in table[2:]]
                rest = "\n".join(ln for ln in lines if not ln.startswith("|")).strip()
                if rest:
                    out.append(rest)
                continue
            text = sec.strip()
            while len(text) > 2000:
                cut = text.rfind("\n", 0, 1500)
                cut = cut if cut > 200 else 1500
                out.append(text[:cut].strip())
                text = text[cut:].strip()
            out.append(text)
    return [c for c in out if c]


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


@mlflow.trace(name="scale_rag")
def rag_answer(env, question):
    if env.endpoint not in _INDEX:
        _INDEX[env.endpoint] = Index(env)
    context = "\n\n---\n\n".join(_INDEX[env.endpoint].search(question))
    system = HEADER + "Relevant business definitions and rules:\n\n" + context + "\n\n" + FINAL_FORMAT
    usage = ScaleUsage()
    messages = [{"role": "system", "content": system}, {"role": "user", "content": question}]
    return parse_final(tool_loop(env, messages, usage)), usage


# --- icm_scale ----------------------------------------------------------------------------

def contract(stage):
    return (SICM / stage / "CONTEXT.md").read_text(encoding="utf-8")


def route(plan_md):
    """Files named on the plan's FILES line that exist, minus the always-loaded ones, max 3."""
    m = re.findall(r"FILES:\s*(.+)", plan_md or "")
    names = re.findall(r"[a-z_]+\.md", m[-1]) if m else []
    known = set(all_files()) - {"index.md", "rules.md", "schema.md"}
    picked = [n for n in dict.fromkeys(names) if n in known][:3]
    return picked or ["metrics.md"]


@mlflow.trace(span_type="AGENT")
def plan(env, question, usage):
    system = ((SICM / "AGENTS.md").read_text(encoding="utf-8") + "\n\nYou are running stage 01_plan only.\n\n"
              + contract("01_plan") + "\n\n# reference/index.md\n" + sref("index.md")
              + "\n\nWrite plan.md as short plain text and end with the FILES line.")
    msg = env.chat([{"role": "system", "content": system}, {"role": "user", "content": question}], usage)
    return text_of(msg.content)


def loaded(names):
    return "".join(f"\n\n# reference/{n}\n{sref(n)}" for n in names)


@mlflow.trace(span_type="AGENT")
def build(env, question, plan_md, files, usage, feedback=None):
    system = ("You are running stage 02_build only.\n\n" + contract("02_build")
              + loaded(["schema.md", "rules.md"] + files)
              + "\n\nUse the run_sql tool to run your query. " + FINAL_FORMAT)
    user = f"Question: {question}\n\n# 01_plan/output/plan.md\n{plan_md}"
    if feedback:
        user += f"\n\n# Review feedback (fix this)\n{feedback}"
    messages = [{"role": "system", "content": system}, {"role": "user", "content": user}]
    text = tool_loop(env, messages, usage)
    final = parse_final(text)
    if not final.get("sql"):
        usage.notes.append("json_retry")
        messages += [{"role": "assistant", "content": text or "(no reply)"},
                     {"role": "user", "content": "Reply now with " + FINAL_FORMAT}]
        final = parse_final(text_of(env.chat(messages, usage).content))
    return final


@mlflow.trace(span_type="AGENT")
def review(env, question, built, files, usage):
    result = env.run_sql(built["sql"], max_rows=10) if built.get("sql") else {"error": "no SQL"}
    system = ("You are running stage 03_review only.\n\n" + contract("03_review") + loaded(["rules.md"] + files)
              + '\n\nReply with ONLY JSON: {"verdict": "PASS"} or {"verdict": "FIX", "reason": "..."}')
    user = (f"Question: {question}\n\n# 02_build/output/query.sql\n{built.get('sql')}\n\n"
            f"# 02_build/output/result.json\n{json.dumps(result)[:3000]}")
    text = text_of(env.chat([{"role": "system", "content": system}, {"role": "user", "content": user}],
                            usage).content)
    try:
        return json.loads(text[text.index("{"):text.rindex("}") + 1])
    except ValueError:
        return {"verdict": "PASS", "note": "unparsed review"}


@mlflow.trace(name="scale_icm")
def icm_answer(env, question):
    usage = ScaleUsage()
    plan_md = plan(env, question, usage)
    files = route(plan_md)
    usage.notes.append("files=" + ",".join(files))
    built = build(env, question, plan_md, files, usage)
    verdict = review(env, question, built, files, usage)
    if verdict.get("verdict") == "FIX":
        usage.notes.append("review_fix")
        built = build(env, question, plan_md, files, usage, feedback=verdict.get("reason", ""))
    return built, usage


ARMS = {"mono_scale": mono_answer, "rag_scale": rag_answer, "icm_scale": icm_answer}
