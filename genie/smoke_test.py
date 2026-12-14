"""Ask each Genie arm a few dev questions and compare with the gold answers.

    python genie/smoke_test.py dev-01 dev-03

Prints the generated SQL, the result and whether it matches
eval/datasets/gold_results.jsonl with eval.grade.same_result: rows in any order,
numbers compared as floats rounded to 2 places.
"""

import json
import sys
from pathlib import Path

from databricks.sdk import WorkspaceClient

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from eval.grade import numeric_rows, same_result  # noqa: E402

DATA = ROOT / "eval" / "datasets"


def ask(w, space_id, question):
    msg = w.genie.start_conversation_and_wait(space_id, question)
    for att in msg.attachments or []:
        if att.query:
            res = w.genie.get_message_attachment_query_result(
                space_id, msg.conversation_id, msg.message_id, att.attachment_id)
            sr = res.statement_response
            rows = (sr.result.data_array or []) if sr and sr.result else []
            return att.query.query, rows
    text = " ".join(a.text.content for a in (msg.attachments or []) if a.text)
    return None, text


def main(ids):
    w = WorkspaceClient()
    spaces = json.loads((ROOT / "genie" / "spaces.json").read_text())
    qs = {q["id"]: q for q in map(json.loads, (DATA / "questions.jsonl").read_text().splitlines())}
    gold = {g["id"]: g for g in map(json.loads, (DATA / "gold_results.jsonl").read_text().splitlines())}
    for key, sp in spaces.items():
        for qid in ids:
            sql, rows = ask(w, sp["space_id"], qs[qid]["question"])
            match = sql is not None and same_result(numeric_rows(rows), numeric_rows(gold[qid]["rows"]))
            print(json.dumps({"arm": key, "id": qid, "question": qs[qid]["question"], "match": match,
                              "rows": rows, "gold": gold[qid]["rows"], "sql": sql}, indent=1))


if __name__ == "__main__":
    main(sys.argv[1:] or ["dev-01", "dev-03"])
