"""Addendum D (AMC): grow the notes folder one note at a time and keep two kinds of memory.

- amc:     AMC v1.0. Every 10 new notes Claude writes a checkpoint draft (fact operations plus
           checkpoint.md). A script merges the operations into checkpoint.json, amc.py verify
           checks the draft, and amc.py promote puts it live. If verify fails, Claude gets the
           errors and tries again (at most 2 more times). The gate is automatic in this test:
           approved_by says so. No human looked at the drafts before they went live.
- amc_ledger: the same roll-ups, but the agent reads a view rendered by a script from the
           live checkpoint.json (active facts, grouped by topic) instead of the LLM's prose
           checkpoint.md. Ledger as the source of truth, Markdown as a view (Bruce, 18 Dec).
           This isolates one thing: prose written by the LLM vs a view built from the ledger.
- amc_topics: the same ledger, split by topic. The agent first picks the topics a question
           needs and loads only those slices (Bruce, 18 Dec: "splitting the ledger by topics").
- summary: the common pattern. Every 10 new notes Claude rewrites its own summary.md from the
           old summary plus the new notes. No fact list, no script check, no gate.

At each snapshot (after note 25, 50, 100, 200) the text the agent would read is saved:
    memory/contexts/amc_n025.md, summary_n025.md, ...

    python -m addendum.amc.memory [--endpoint ...]

Writes memory/amc/ (the live AMC folder with _archive/), memory/summary/, memory/contexts/,
and memory/build_log.jsonl (tokens per roll-up call).
"""

import argparse
import hashlib
import json
import shutil
import time
from pathlib import Path

from addendum.amc import amc as AMC
from addendum.amc.questions import SNAPSHOTS
from addendum.amc.timeline import build as build_notes

HERE = Path(__file__).resolve().parent
MEM = HERE / "memory"
EVERY = 10            # AMC default: a checkpoint is due at 10 new files
TOKEN_BUDGET = 3000   # checkpoint.md and summary.md limit (chars / 4)
MAX_OUT = 16000
GATE = "auto (benchmark run, no human review)"
TOPICS = ["fiscal year", "net revenue", "gross revenue", "express shipping", "priority accounts",
          "region groups", "late lines", "rounding and output", "other rules", "team and operations"]

AMC_SYSTEM = f"""You run the AMC checkpoint step for one memory folder.
AMC = Agent Memory Checkpoints, spec v1.0. The folder holds a data team's project notes.
A data agent reads checkpoint.md plus newer notes to answer SQL questions, so business rules
and decisions must be exact.

You get: the current checkpoint.md, the list of current active facts, the next free fact id,
and the new notes, oldest first. Write the fact operations and the new checkpoint.md.

Fact rules:
- Keep every fact. Never remove one. You can only add facts or change their status.
- New fact: op "add" with the next free id (F001, F002, ...), its text, its source file and a
  topic. The topic MUST be one of: {", ".join(TOPICS)}.
  A note with only routine content (run logs, standups, access requests) still needs one fact:
  add it with status "dropped" and reason "routine, no lasting effect".
- Changed fact: op "change" with the same id, the new text and the new source.
- No longer true: op "supersede" with superseded_by = the id of the active fact that replaces
  it (add that fact first) and a reason.
- No longer matters: op "drop" with a reason.
- Every new note must be the source of at least one fact.
- A proposal is not a decision. Record it, but do not change a rule until a note decides it.

checkpoint.md:
- What is true now, and the decisions behind it. A state, not a diary.
- Tag each active fact where you use it, like [F007]. Every active fact must be tagged once
  or more. Never tag a superseded or dropped fact.
- At most {TOKEN_BUDGET * 4} characters.

Reply with ONLY one JSON object:
{{"ops": [
  {{"op": "add", "id": "F012", "text": "...", "source": ["0012-name.md"], "status": "active",
    "topic": "fiscal year"}},
  {{"op": "add", "id": "F013", "text": "...", "source": ["0013-name.md"], "status": "dropped",
    "reason": "routine, no lasting effect"}},
  {{"op": "change", "id": "F003", "text": "...", "source": ["0014-name.md"]}},
  {{"op": "supersede", "id": "F002", "superseded_by": "F012", "reason": "..."}},
  {{"op": "drop", "id": "F004", "reason": "..."}}
 ],
 "checkpoint_md": "# Checkpoint\\n..."}}"""

SUMMARY_SYSTEM = f"""You keep the memory summary for a data agent. The folder holds a data team's
project notes. The agent reads summary.md plus newer notes to answer SQL questions, so business
rules and decisions must be exact.

You get the current summary.md and the new notes, oldest first. Rewrite summary.md so it says
what is true now. Keep what still matters, leave out what does not.
At most {TOKEN_BUDGET * 4} characters. Reply with only the new summary.md, in Markdown."""


class Log:
    def __init__(self, path):
        self.path = path
        path.write_text("", encoding="utf-8")

    def add(self, arm, n, attempt, resp, secs):
        u = resp.usage.model_dump() if resp.usage else {}
        row = {"arm": arm, "through": n, "attempt": attempt, "seconds": round(secs, 1),
               "prompt_tokens": u.get("prompt_tokens", 0),
               "completion_tokens": u.get("completion_tokens", 0)}
        with self.path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(row) + "\n")
        return row


def chat(env, messages, log, arm, n, attempt):
    from agents.common import text_of
    t0 = time.time()
    resp = env.client.chat.completions.create(model=env.endpoint, messages=messages,
                                              max_tokens=MAX_OUT)
    row = log.add(arm, n, attempt, resp, time.time() - t0)
    print(f"  {arm} through {n:04d} try {attempt}: {row['prompt_tokens']}+"
          f"{row['completion_tokens']} tok, {row['seconds']}s")
    return text_of(resp.choices[0].message.content)


def notes_block(files):
    return "\n\n".join(f"## {p.name}\n\n{p.read_text(encoding='utf-8')}" for p in files)


def parse_json(text):
    start, end = text.index("{"), text.rindex("}") + 1
    return json.loads(text[start:end])


def fact_hash(f):
    """Short hash of what a fact says. A key-by-key diff of id -> hash shows every change."""
    key = json.dumps([f.get("text"), f.get("status"), f.get("superseded_by")], ensure_ascii=False)
    return hashlib.sha256(key.encode("utf-8")).hexdigest()[:12]


def merge(old, ops, version=0):
    """Apply the LLM's fact operations to the old fact list. Mechanical, so a script does it.
    Points a superseded fact at the end of its chain, so superseded_by stays active.
    Stamps each fact with a hash and the checkpoint version where it last changed."""
    facts = {f["id"]: dict(f) for f in old}
    for op in ops:
        kind, fid = op.get("op"), op.get("id")
        if kind == "add" and fid not in facts:
            facts[fid] = {"id": fid, "text": op.get("text", ""), "status": op.get("status", "active"),
                          "source": list(op.get("source", []))}
            if op.get("reason"):
                facts[fid]["reason"] = op["reason"]
            if op.get("topic"):
                facts[fid]["topic"] = op["topic"]
        elif fid in facts and kind == "change":
            facts[fid]["text"] = op.get("text", facts[fid]["text"])
            facts[fid]["source"] = sorted(set(facts[fid]["source"]) | set(op.get("source", [])))
        elif fid in facts and kind == "supersede":
            facts[fid].update(status="superseded", superseded_by=op.get("superseded_by"),
                              reason=op.get("reason", ""))
        elif fid in facts and kind == "drop":
            facts[fid].update(status="dropped", reason=op.get("reason", ""))
    for f in facts.values():
        seen = set()
        while (f.get("status") == "superseded" and f.get("superseded_by") in facts
               and facts[f["superseded_by"]].get("status") == "superseded"
               and f["superseded_by"] not in seen):
            seen.add(f["superseded_by"])
            f["superseded_by"] = facts[f["superseded_by"]]["superseded_by"]
    for f in facts.values():
        if f.get("topic") not in TOPICS:
            f["topic"] = "other rules"
        h = fact_hash(f)
        if f.get("hash") != h:
            f["hash"], f["changed_in"] = h, version
    return sorted(facts.values(), key=lambda f: int(f["id"][1:]))


def amc_rollup(env, folder, log, n):
    """One AMC checkpoint: draft, verify (retry with errors), promote. Returns True if live."""
    data, through = AMC.current(folder)
    pending = [p for _, p in AMC.commits(folder, through)]
    old_facts = data.get("facts", [])
    active = [f for f in old_facts if f["status"] == "active"]
    next_id = max([int(f["id"][1:]) for f in old_facts] + [0]) + 1
    user = ("# Current checkpoint.md\n\n" + (AMC.read_text(folder / "checkpoint.md") or "(none yet)")
            + "\n\n# Current active facts\n\n"
            + ("\n".join(f"- {f['id']}: {f['text']} (source: {', '.join(f['source'])})" for f in active)
               or "(none)")
            + f"\n\nNext free fact id: F{next_id:03d}\n\n# New notes\n\n" + notes_block(pending))
    messages = [{"role": "system", "content": AMC_SYSTEM}, {"role": "user", "content": user}]
    draft = folder / AMC.DRAFT
    for attempt in (1, 2, 3):
        text = chat(env, messages, log, "amc", n, attempt)
        try:
            out = parse_json(text)
            facts = merge(old_facts, out.get("ops", []), int(data.get("version", 0)) + 1)
            md = out.get("checkpoint_md", "")
        except (ValueError, KeyError, TypeError) as exc:
            errors = [f"Reply was not the JSON object asked for: {exc}"]
        else:
            draft.mkdir(exist_ok=True)
            new = {"amc": AMC.AMC_VERSION, "version": int(data.get("version", 0)) + 1,
                   "covers_through": int(pending[-1].name[:4]), "token_budget": TOKEN_BUDGET,
                   "approved_by": "", "approved_on": "", "facts": facts}
            (draft / "checkpoint.json").write_text(json.dumps(new, indent=2) + "\n", encoding="utf-8")
            (draft / "checkpoint.md").write_text(md, encoding="utf-8")
            errors, report, _, _ = AMC.check_draft(folder)
            (draft / "changes.md").write_text(report, encoding="utf-8")
        if not errors:
            AMC.cmd_promote(folder, GATE)
            return True
        print(f"  verify failed ({len(errors)}): {errors[:3]}")
        messages += [{"role": "assistant", "content": text or "(empty)"},
                     {"role": "user", "content": "amc.py verify failed:\n" + "\n".join(
                         f"- {e}" for e in errors[:40]) + "\nFix it. Reply with the full JSON object again."}]
    shutil.rmtree(draft, ignore_errors=True)
    print(f"  AMC checkpoint through {n:04d} NOT promoted. The old checkpoint stays live.")
    return False


def summary_rollup(env, folder, log, n):
    state = json.loads((folder / "state.json").read_text()) if (folder / "state.json").exists() \
        else {"covers_through": 0}
    pending = sorted(p for p in folder.glob("[0-9][0-9][0-9][0-9]-*.md")
                     if int(p.name[:4]) > state["covers_through"])
    user = ("# Current summary.md\n\n" + (AMC.read_text(folder / "summary.md") or "(none yet)")
            + "\n\n# New notes\n\n" + notes_block(pending))
    text = chat(env, [{"role": "system", "content": SUMMARY_SYSTEM},
                      {"role": "user", "content": user}], log, "summary", n, 1)
    (folder / "summary.md").write_text(text.strip() + "\n", encoding="utf-8")
    (folder / "state.json").write_text(json.dumps({"covers_through": n}))
    arch = folder / "_old"
    arch.mkdir(exist_ok=True)
    for p in pending:
        shutil.move(str(p), str(arch / p.name))


def topic_slices(data):
    """Active facts by topic, as Markdown. Built by code from the ledger, not by the LLM."""
    by_topic = {}
    for f in data.get("facts", []):
        if f.get("status") == "active":
            by_topic.setdefault(f.get("topic") or "other rules", []).append(f)
    return {t: f"## {t}\n" + "\n".join(
        f"- [{f['id']}] {f['text']} (source: {', '.join(f['source'])})" for f in by_topic[t])
        for t in TOPICS if t in by_topic}


def ledger_view(data, topics=None):
    """checkpoint.md as a view of the ledger: active facts by topic (all, or only `topics`)."""
    slices = topic_slices(data)
    head = (f"Ledger v{data.get('version')}, covers notes through {data.get('covers_through', 0):04d}. "
            "Active facts only.")
    keep = [slices[t] for t in slices if topics is None or t in topics]
    return head + "\n\n" + "\n\n".join(keep)


def tail(folder, after):
    return sorted(p for p in folder.glob("[0-9][0-9][0-9][0-9]-*.md") if int(p.name[:4]) > after)


def save_contexts(n, amc_dir, sum_dir, ctx_dir):
    _, through = AMC.current(amc_dir)
    ckpt = AMC.read_text(amc_dir / "checkpoint.md")
    amc_text = ((f"# Memory checkpoint (approved state of notes 0001-{through:04d})\n\n" + ckpt
                 if ckpt else "") + "\n\n# Newer notes\n\n" + notes_block(tail(amc_dir, through)))
    (ctx_dir / f"amc_n{n:03d}.md").write_text(amc_text, encoding="utf-8")
    data, _ = AMC.current(amc_dir)
    led = ((f"# Memory ledger view (approved state of notes 0001-{through:04d})\n\n" + ledger_view(data)
            if data else "") + "\n\n# Newer notes\n\n" + notes_block(tail(amc_dir, through)))
    (ctx_dir / f"amc_ledger_n{n:03d}.md").write_text(led, encoding="utf-8")
    (ctx_dir / f"amc_topics_n{n:03d}.json").write_text(json.dumps({
        "through": through, "head": data and ledger_view(data, topics=[]),
        "slices": topic_slices(data) if data else {},
        "tail": notes_block(tail(amc_dir, through))}, indent=1), encoding="utf-8")
    st = json.loads((sum_dir / "state.json").read_text()) if (sum_dir / "state.json").exists() \
        else {"covers_through": 0}
    summ = AMC.read_text(sum_dir / "summary.md")
    sum_text = ((f"# Memory summary (notes 0001-{st['covers_through']:04d})\n\n" + summ if summ else "")
                + "\n\n# Newer notes\n\n" + notes_block(tail(sum_dir, st["covers_through"])))
    (ctx_dir / f"summary_n{n:03d}.md").write_text(sum_text, encoding="utf-8")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--endpoint", default=None)
    ap.add_argument("--upto", type=int, default=max(SNAPSHOTS))
    a = ap.parse_args()
    import settings
    from agents.common import Env
    env = Env(a.endpoint or settings.claude_endpoint())

    if MEM.exists():
        shutil.rmtree(MEM)
    amc_dir, sum_dir, ctx_dir = MEM / "amc", MEM / "summary", MEM / "contexts"
    for d in (amc_dir, sum_dir, ctx_dir):
        d.mkdir(parents=True)
    log = Log(MEM / "build_log.jsonl")
    ok = fail = 0
    for n, name, text in build_notes():
        if n > a.upto:
            break
        for d in (amc_dir, sum_dir):
            (d / name).write_text(text, encoding="utf-8")
        if n in SNAPSHOTS:
            save_contexts(n, amc_dir, sum_dir, ctx_dir)
            print(f"snapshot {n}: contexts saved")
        _, through = AMC.current(amc_dir)
        if len(AMC.commits(amc_dir, through)) >= EVERY:
            if amc_rollup(env, amc_dir, log, n):
                ok += 1
            else:
                fail += 1
        st = json.loads((sum_dir / "state.json").read_text()) if (sum_dir / "state.json").exists() \
            else {"covers_through": 0}
        if n - st["covers_through"] >= EVERY:
            summary_rollup(env, sum_dir, log, n)
    print(f"AMC checkpoints promoted: {ok}, not promoted: {fail}")


if __name__ == "__main__":
    main()
