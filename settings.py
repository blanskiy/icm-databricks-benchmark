"""Your own workspace settings. Nothing here is specific to one person.

The workspace itself comes from your Databricks CLI login (`databricks auth login --host <url>`).
The SQL warehouse id comes from the environment variable ICM_WAREHOUSE_ID, or from a file
named .env.local in the repo root (git ignores it). Start from settings.example.env:

    cp settings.example.env .env.local   # then fill in your warehouse id
"""

import os
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LOCAL = ROOT / ".env.local"


def _load_local() -> None:
    if not LOCAL.exists():
        return
    for line in LOCAL.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            key, value = line.split("=", 1)
            os.environ.setdefault(key.strip(), value.strip().strip('"'))


_load_local()


def warehouse_id() -> str:
    wid = os.environ.get("ICM_WAREHOUSE_ID", "").strip()
    if not wid:
        raise SystemExit("Set ICM_WAREHOUSE_ID (see settings.example.env): "
                         "your SQL warehouse id, from SQL Warehouses > your warehouse > Overview.")
    return wid


@lru_cache(maxsize=1)
def user_name() -> str:
    """The signed-in user's name in the workspace (usually an email), from the CLI login."""
    from databricks.sdk import WorkspaceClient
    return WorkspaceClient().current_user.me().user_name


def experiment() -> str:
    """The MLflow experiment the dev bundle deploys: /Users/<you>/[dev <short name>] ..."""
    if os.environ.get("ICM_EXPERIMENT"):
        return os.environ["ICM_EXPERIMENT"]
    user = user_name()
    short = user.split("@")[0]
    return f"/Users/{user}/[dev {short}] icm-benchmark-dev"


def claude_endpoint() -> str:
    """The Claude serving endpoint the dev bundle deploys: dev_<short name>_icm-claude-sonnet-5-5."""
    return os.environ.get("ICM_CLAUDE_ENDPOINT") or f"dev_{user_name().split('@')[0]}_icm-claude-sonnet-5-5"


def genie_folder() -> str:
    """Workspace folder for the Genie Agents this repo creates."""
    return os.environ.get("ICM_GENIE_FOLDER") or f"/Workspace/Users/{user_name()}/icm-benchmark/genie"
