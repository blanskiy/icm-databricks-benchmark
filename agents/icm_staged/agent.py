"""Arm C, ICM staged: plan -> build -> review, each stage loads only the files its contract names.

Stage contracts live in icm/0X_*/CONTEXT.md. Outputs pass between stages as plain text,
and each one is recorded on the trace so a human can read it.
"""

import json

import mlflow

from agents.common import FINAL_FORMAT, ROOT, Usage, parse_final, ref, text_of, tool_loop

ICM = ROOT / "icm"


def contract(stage):
    return (ICM / stage / "CONTEXT.md").read_text(encoding="utf-8")


def map_text():
    return (ICM / "AGENTS.md").read_text(encoding="utf-8")


@mlflow.trace(span_type="AGENT")
def plan(env, question, usage):
    system = (map_text() + "\n\nYou are running stage 01_plan only.\n\n" + contract("01_plan")
              + "\n\n# reference/metrics.md\n" + ref("metrics.md")
              + "\n\nWrite plan.md as short plain text: metric, tables, filters, grain, assumptions.")
    msg = env.chat([{"role": "system", "content": system},
                    {"role": "user", "content": question}], usage)
    return text_of(msg.content)


@mlflow.trace(span_type="AGENT")
def build(env, question, plan_md, usage, feedback=None):
    system = ("You are running stage 02_build only.\n\n" + contract("02_build")
              + "\n\n# reference/schema.md\n" + ref("schema.md")
              + "\n\n# reference/rules.md\n" + ref("rules.md")
              + "\n\nUse the run_sql tool to run your query. " + FINAL_FORMAT)
    user = f"Question: {question}\n\n# 01_plan/output/plan.md\n{plan_md}"
    if feedback:
        user += f"\n\n# Review feedback (fix this)\n{feedback}"
    messages = [{"role": "system", "content": system}, {"role": "user", "content": user}]
    text = tool_loop(env, messages, usage)
    final = parse_final(text)
    if not final.get("sql"):
        # Contract: build always ends with the final JSON. Ask once more if it didn't.
        usage.notes.append("json_retry")
        messages += [{"role": "assistant", "content": text or "(no reply)"},
                     {"role": "user", "content": "Reply now with " + FINAL_FORMAT}]
        final = parse_final(text_of(env.chat(messages, usage).content))
    return final


@mlflow.trace(span_type="AGENT")
def review(env, question, built, usage):
    result = env.run_sql(built["sql"], max_rows=10) if built.get("sql") else {"error": "no SQL"}
    system = ("You are running stage 03_review only.\n\n" + contract("03_review")
              + "\n\n# reference/rules.md\n" + ref("rules.md")
              + "\n\n# reference/metrics.md\n" + ref("metrics.md")
              + '\n\nReply with ONLY JSON: {"verdict": "PASS"} or {"verdict": "FIX", "reason": "..."}')
    user = (f"Question: {question}\n\n# 02_build/output/query.sql\n{built.get('sql')}\n\n"
            f"# 02_build/output/result.json\n{json.dumps(result)[:3000]}")
    text = env.chat([{"role": "system", "content": system},
                     {"role": "user", "content": user}], usage).content
    text = text_of(text)
    try:
        start, end = text.index("{"), text.rindex("}") + 1
        return json.loads(text[start:end])
    except ValueError:
        return {"verdict": "PASS", "note": "unparsed review"}


@mlflow.trace(name="arm_c_icm")
def answer(env, question):
    usage = Usage()
    plan_md = plan(env, question, usage)
    built = build(env, question, plan_md, usage)
    verdict = review(env, question, built, usage)
    if verdict.get("verdict") == "FIX":
        usage.notes.append("review_fix")
        built = build(env, question, plan_md, usage, feedback=verdict.get("reason", ""))
    return built, usage



