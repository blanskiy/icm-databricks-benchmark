"""G1 hand-built: the typical way people set up a Genie space.

The 8 samples.tpch tables plus ONE general-instructions text block holding
icm/reference/metrics.md and rules.md verbatim. No example SQL, no SQL
snippets, no joins, no column descriptions.

    python genie/hand_built/build.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import create_or_update, export_space, newid, read_ref, record_space, table_sources  # noqa: E402

TITLE = "ICM bench G1 hand-built"
DESCRIPTION = "ICM benchmark arm G1: TPC-H tables with the metric and rule files pasted as one instruction block."


def build() -> dict:
    text = read_ref("metrics.md").strip() + "\n\n" + read_ref("rules.md").strip() + "\n"
    return {
        "version": 2,
        "data_sources": {"tables": table_sources()},
        "instructions": {"text_instructions": [{"id": newid(), "content": [text]}]},
    }


if __name__ == "__main__":
    space_id = create_or_update(TITLE, DESCRIPTION, build())
    export_space(space_id, Path(__file__).parent / "space.json")
    record_space("g1_hand_built", TITLE, space_id)
