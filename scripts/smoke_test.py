"""Smoke test: one traced Claude call through Databricks Model Serving.

Uses the Databricks CLI login (profile DEFAULT) for auth. Logs the call as an
MLflow trace in the dev experiment and prints the reply, token usage and trace id.

    python scripts/smoke_test.py [endpoint-name]
"""

import sys
from pathlib import Path

import mlflow
from databricks.sdk import WorkspaceClient
from openai import OpenAI

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import settings  # noqa: E402
from settings import experiment  # noqa: E402

# Names as the dev bundle target deploys them (development mode adds the
# "dev_blanskiy_" / "[dev blanskiy] " prefixes). The endpoint calls Claude
# through your own Anthropic key (resources/claude_endpoint.yml).


def main(endpoint: str | None = None) -> None:
    endpoint = endpoint or settings.claude_endpoint()
    mlflow.set_tracking_uri("databricks")
    mlflow.set_experiment(experiment())
    mlflow.openai.autolog()

    # serving_endpoints.get_open_ai_client() needs httpx, which openai>=3 no
    # longer ships, so build the client from the SDK's auth headers instead.
    w = WorkspaceClient()
    auth = w.config.authenticate()["Authorization"].removeprefix("Bearer ")
    client = OpenAI(base_url=f"{w.config.host}/serving-endpoints", api_key=auth)
    resp = client.chat.completions.create(
        model=endpoint,
        messages=[{"role": "user", "content": "Reply with OK"}],
        max_tokens=10,  # no temperature: Claude Sonnet 5.5 rejects it
    )

    print("endpoint:", endpoint)
    print("reply:", resp.choices[0].message.content)
    u = resp.usage
    print(f"tokens: prompt={u.prompt_tokens} completion={u.completion_tokens} total={u.total_tokens}")
    print("trace id:", mlflow.get_last_active_trace_id())


if __name__ == "__main__":
    main(*sys.argv[1:2])
