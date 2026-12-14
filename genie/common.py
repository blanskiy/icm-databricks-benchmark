"""Shared setup for the two Genie Agent arms (G1 hand-built, G2 ICM-built).

Fairness: both arms get the same tables, the same warehouse and the same rule
files. Only the packaging differs. Each build script is rerunnable: it finds its
space by title and updates it, or creates it if it doesn't exist yet.

Uses the Databricks CLI login (profile DEFAULT). Run from the repo root.
"""

import json
import uuid
from pathlib import Path

from databricks.sdk import WorkspaceClient

ROOT = Path(__file__).resolve().parent.parent
REF = ROOT / "icm" / "reference"
SPACES_FILE = ROOT / "genie" / "spaces.json"

WAREHOUSE_ID = "b440b935db0296bf"  # Serverless Starter Warehouse
PARENT_PATH = "/Workspace/Users/blanskiy@gmail.com/icm-benchmark/genie"
CATALOG_SCHEMA = "samples.tpch"
TABLES = ["customer", "lineitem", "nation", "orders", "part", "partsupp", "region", "supplier"]


def newid() -> str:
    return uuid.uuid4().hex


def read_ref(name: str) -> str:
    return (REF / name).read_text(encoding="utf-8")


def table_sources(descriptions: dict[str, str] | None = None) -> list[dict]:
    """The same 8 tables for both arms, sorted by identifier as the API requires."""
    out = []
    for t in sorted(TABLES):
        src = {"identifier": f"{CATALOG_SCHEMA}.{t}"}
        if descriptions and descriptions.get(t):
            src["description"] = [descriptions[t]]
        out.append(src)
    return out


def sort_ids(items: list[dict]) -> list[dict]:
    return sorted(items, key=lambda x: x["id"])


def find_space(w: WorkspaceClient, title: str) -> str | None:
    token = None
    while True:
        resp = w.genie.list_spaces(page_token=token)
        for s in resp.spaces or []:
            if s.title == title:
                return s.space_id
        token = resp.next_page_token
        if not token:
            return None


def stable_ids(space: dict) -> dict:
    """Replace every random id with one derived from the item's content.

    Rebuilding from unchanged reference files then gives an identical space, so
    a rule change shows up as a small diff in space.json. Arrays are re-sorted
    by the new ids, as the API requires.
    """
    def walk(o):
        if isinstance(o, list):
            items = [walk(x) for x in o]
            if items and all(isinstance(x, dict) and "id" in x for x in items):
                for x in items:
                    body = {k: v for k, v in x.items() if k != "id"}
                    x["id"] = uuid.uuid5(uuid.NAMESPACE_URL, json.dumps(body, sort_keys=True)).hex
                items.sort(key=lambda x: x["id"])
            return items
        if isinstance(o, dict):
            return {k: walk(v) for k, v in o.items()}
        return o
    return walk(space)


def create_or_update(title: str, description: str, space: dict) -> str:
    """Create the space, or replace the config of the existing one with the same title."""
    w = WorkspaceClient()
    serialized = json.dumps(stable_ids(space))
    space_id = find_space(w, title)
    if space_id:
        w.genie.update_space(space_id, serialized_space=serialized, title=title,
                             description=description, warehouse_id=WAREHOUSE_ID)
        print(f"updated {title}: {space_id}")
    else:
        w.workspace.mkdirs(PARENT_PATH)
        created = w.genie.create_space(WAREHOUSE_ID, serialized, title=title,
                                       description=description, parent_path=PARENT_PATH)
        space_id = created.space_id
        print(f"created {title}: {space_id}")
    return space_id


def export_space(space_id: str, out_file: Path) -> dict:
    """Save the space's stored serialized JSON (what Genie actually holds)."""
    w = WorkspaceClient()
    s = w.genie.get_space(space_id, include_serialized_space=True)
    space = json.loads(s.serialized_space)
    out_file.write_text(json.dumps(space, indent=2) + "\n", encoding="utf-8")
    return space


def record_space(key: str, title: str, space_id: str) -> None:
    data = json.loads(SPACES_FILE.read_text()) if SPACES_FILE.exists() else {}
    data[key] = {"title": title, "space_id": space_id, "warehouse_id": WAREHOUSE_ID}
    SPACES_FILE.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
