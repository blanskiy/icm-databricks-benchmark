"""G1 hand-built: the typical way people set up a Genie space.

The 8 samples.tpch tables plus ONE general-instructions text block holding
icm/reference/metrics.md, rules.md and schema.md verbatim (the same three
files G2 is generated from, so both arms get identical information). No example SQL, no SQL
snippets, no joins, no column descriptions.

    python genie/hand_built/build.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import (  # noqa: E402
    create_or_update,
    export_space,
    newid,
    read_ref,
    record_space,
    table_sources,
)

TITLE = "ICM bench G1 hand-built"
DESCRIPTION = "ICM benchmark arm G1: TPC-H tables with the metric, rule and schema files pasted as one instruction block."


def build() -> dict:
    text = "\n\n".join(read_ref(f).strip() for f in ("metrics.md", "rules.md", "schema.md")) + "\n"
    return {
        "version": 2,
        "data_sources": {"tables": table_sources()},
        "instructions": {"text_instructions": [{"id": newid(), "content": [text]}]},
    }


if __name__ == "__main__":
    space_id = create_or_update(TITLE, DESCRIPTION, build())
    export_space(space_id, Path(__file__).parent / "space.json")
    record_space("g1_hand_built", TITLE, space_id)
