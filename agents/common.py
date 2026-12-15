"""Shared parts for the code-agent arms: model client, SQL tool, tool loop, usage tally.

Every arm uses the same client, tool, limits and final-answer format. Only the context differs.
"""

import json
import re
import time
from dataclasses import dataclass, field
from pathlib import Path

import mlflow
from databricks.sdk import WorkspaceClient
from databricks.sdk.service.sql import StatementState
from openai import OpenAI

from settings import warehouse_id

ROOT = Path(__file__).resolve().parent.parent
REF = ROOT / "icm" / "reference"
MAX_STEPS = 6          # tool-loop turns per call
MAX_TOKENS = 1500
MAX_ROWS = 30          # rows the SQL tool shows the model

FINAL_FORMAT = (
    "When you are done, reply with ONLY a JSON object on the last line: "
    '{"sql": "<the one final SQL query>", "answer": "<one short sentence>"}'
)

SQL_TOOL = {
    "type": "function",
    "function": {
        "name": "run_sql",
        "description": "Run one read-only SELECT on Databricks SQL (samples.tpch) and see the rows.",
        "parameters": {
            "type": "object",
            "properties": {"query": {"type": "string", "description": "A single SELECT statement"}},
            "required": ["query"],
        },
    },
}


def text_of(content):
    """Message content as plain text. Claude can return a list of blocks
    (reasoning + text) instead of a string; keep only the text blocks."""
    if isinstance(content, list):
        return "".join(b.get("text", "") for b in content
                       if isinstance(b, dict) and b.get("type") == "text")
    return content or ""


def ref(name):
    return (REF / name).read_text(encoding="utf-8")


@dataclass
class Usage:
    calls: int = 0
    prompt_tokens: int = 0
    completion_tokens: int = 0
    sql_runs: int = 0
    notes: list = field(default_factory=list)

    def add(self, resp):
        self.calls += 1
        if resp.usage:
            self.prompt_tokens += resp.usage.prompt_tokens or 0
            self.completion_tokens += resp.usage.completion_tokens or 0


class Env:
    """Model client + warehouse, built once per run."""

    def __init__(self, endpoint, temperature=None):
        self.w = WorkspaceClient()
        token = self.w.config.authenticate()["Authorization"].removeprefix("Bearer ")
        self.client = OpenAI(base_url=f"{self.w.config.host}/serving-endpoints", api_key=token)
        self.endpoint = endpoint
        self.temperature = temperature  # None for models that reject it (Claude Sonnet 5.5)

    def chat(self, messages, usage, tools=None):
        kwargs = {"model": self.endpoint, "messages": messages, "max_tokens": MAX_TOKENS}
        if self.temperature is not None:
            kwargs["temperature"] = self.temperature
        if tools:
            kwargs["tools"] = tools
        resp = self.client.chat.completions.create(**kwargs)
        usage.add(resp)
        return resp.choices[0].message

    @mlflow.trace(span_type="TOOL")
    def run_sql(self, query, max_rows=MAX_ROWS):
        if not re.match(r"^\s*(WITH|SELECT)\b", query, re.I) or ";" in query.strip().rstrip(";"):
            return {"error": "Only one read-only SELECT is allowed."}
        r = self.w.statement_execution.execute_statement(
            statement=query, warehouse_id=warehouse_id(), wait_timeout="50s")
        while r.status.state in (StatementState.PENDING, StatementState.RUNNING):
            time.sleep(1)
            r = self.w.statement_execution.get_statement(r.statement_id)
        if r.status.state != StatementState.SUCCEEDED:
            return {"error": str(r.status.error)}
        cols = [c.name for c in r.manifest.schema.columns]
        rows = (r.result.data_array or []) if r.result else []
        return {"columns": cols, "rows": rows[:max_rows], "row_count": len(rows)}


def tool_loop(env, messages, usage):
    """Let the model call run_sql until it gives a final answer. Returns the final text."""
    for _ in range(MAX_STEPS):
        msg = env.chat(messages, usage, tools=[SQL_TOOL])
        if not msg.tool_calls:
            return text_of(msg.content)
        messages.append({"role": "assistant", "content": msg.content or "",
                         "tool_calls": [tc.model_dump() for tc in msg.tool_calls]})
        for tc in msg.tool_calls:
            try:
                query = json.loads(tc.function.arguments).get("query", "")
            except json.JSONDecodeError:
                query = ""
            usage.sql_runs += 1
            result = env.run_sql(query)
            messages.append({"role": "tool", "tool_call_id": tc.id,
                             "content": json.dumps(result)[:6000]})
    usage.notes.append("max_steps")
    messages.append({"role": "user", "content": "Stop using tools now. " + FINAL_FORMAT})
    return text_of(env.chat(messages, usage).content)


def parse_final(text):
    """Pull {"sql", "answer"} out of the model's last JSON object."""
    for match in reversed(list(re.finditer(r"\{.*\}", text or "", re.S))):
        try:
            data = json.loads(match.group(0))
            if isinstance(data, dict) and data.get("sql"):
                return data
        except json.JSONDecodeError:
            continue
    return {"sql": None, "answer": (text or "").strip()[-300:]}
