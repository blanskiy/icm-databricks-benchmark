"""Edit G1's instruction block in place, the way a person updates a hand-built space.

A hand-built space has no source files behind it: someone opens the space, finds the
old wording in its one instruction block, types the new wording, and saves. This
script does exactly that, scripted for reproducibility (H5 change-cost test):

    python genie/hand_built/edit_instruction.py --replace "OLD" "NEW" [--replace ...]

Each OLD must occur exactly once in the live block. Prints one line per edit (a manual
"find text, retype it" step) and how many lines of the block changed.
"""

import argparse
import difflib
import json
import sys
from pathlib import Path

from databricks.sdk import WorkspaceClient

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import SPACES_FILE, export_space, warehouse_id  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--replace", nargs=2, action="append", metavar=("OLD", "NEW"), required=True)
    a = ap.parse_args()

    space_id = json.loads(SPACES_FILE.read_text())["g1_hand_built"]["space_id"]
    w = WorkspaceClient()
    space = json.loads(w.genie.get_space(space_id, include_serialized_space=True).serialized_space)
    block = space["instructions"]["text_instructions"][0]
    before = "".join(block["content"])
    after = before
    for i, (old, new) in enumerate(a.replace, 1):
        n = after.count(old)
        if n != 1:
            sys.exit(f"edit {i}: found {n} times, need exactly 1: {old!r}")
        after = after.replace(old, new)
        print(f"step {i}: replaced {old!r} -> {new!r}")
    changed = sum(1 for d in difflib.ndiff(before.splitlines(), after.splitlines()) if d.startswith("- "))
    block["content"] = [after]
    w.genie.update_space(space_id, serialized_space=json.dumps(space), warehouse_id=warehouse_id())
    export_space(space_id, Path(__file__).parent / "space.json")
    print(f"saved {space_id}: {len(a.replace)} text edits, {changed} lines of the block changed")


if __name__ == "__main__":
    main()
