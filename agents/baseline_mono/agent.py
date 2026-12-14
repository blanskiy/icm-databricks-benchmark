"""Arm A, monolithic: one agent, all rules in one big system prompt."""

import mlflow

from agents.common import FINAL_FORMAT, Usage, parse_final, ref, tool_loop

SYSTEM = (
    "You are a data analyst. Answer business questions about the TPC-H data in samples.tpch "
    "with one correct SQL query. Use the run_sql tool to check your query.\n\n"
    + ref("metrics.md") + "\n\n" + ref("rules.md") + "\n\n" + ref("schema.md") + "\n\n" + FINAL_FORMAT
)


@mlflow.trace(name="arm_a_mono")
def answer(env, question):
    usage = Usage()
    messages = [{"role": "system", "content": SYSTEM}, {"role": "user", "content": question}]
    final = parse_final(tool_loop(env, messages, usage))
    return final, usage
