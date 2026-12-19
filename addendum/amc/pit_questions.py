"""Addendum D (AMC), point-in-time test: 20 questions about the rules on a past date.

Each question asks for a number under the rules that were in force on a given date, not
today's rules. The questions are asked once, after the last note (200, or 600 for stress).
The gold SQL uses the rule state on that date. Two kinds of wrong answers are counted:

- "current": the answer matches today's rules. The memory forgot the past, or the agent
  ignored the date.
- "other_date": the answer matches the rules of another period. The memory kept the
  history, but the dates were wrong or unclear.

A decision takes effect on the date of its note. No question uses a date that has a rule
note on it, so there is no "same day" doubt.

    [AMC_SCENARIO=stress] python -m addendum.amc.pit_questions
"""

import datetime
import json

from addendum.amc.questions import DATA, TEMPLATES
from addendum.amc.timeline import EVENTS, N_NOTES, SCENARIO, note_date, state_at

# (question template, date). About one in six asks for a date where the rules equal today's
# rules (a control). Every date is after the note that introduced the rules it needs.
PAIRS_BASE = [
    ("q02", "2026-01-12"), ("q04", "2026-01-28"), ("q03", "2026-02-10"), ("q07", "2026-02-20"),
    ("q01", "2026-03-02"), ("q12", "2026-03-02"), ("q18", "2026-03-20"), ("q06", "2026-04-10"),
    ("q08", "2026-04-10"), ("q09", "2026-05-12"), ("q16", "2026-05-12"), ("q13", "2026-06-15"),
    ("q11", "2026-06-15"), ("q10", "2026-07-01"), ("q17", "2026-07-24"), ("q15", "2026-08-10"),
    ("q05", "2026-08-24"), ("q19", "2026-09-10"), ("q14", "2026-09-23"), ("q20", "2026-10-05"),
]
PAIRS_STRESS = [
    ("s01", "2026-02-02"), ("s02", "2026-03-10"), ("s03", "2026-05-15"), ("s04", "2026-06-10"),
    ("s06", "2026-07-10"), ("s14", "2026-08-01"), ("s05", "2026-08-05"), ("s07", "2026-09-01"),
    ("s10", "2026-09-30"), ("s08", "2026-12-25"), ("s16", "2027-01-10"), ("s11", "2027-03-01"),
    ("s17", "2027-03-15"), ("s12", "2027-04-15"), ("s09", "2027-06-01"), ("s15", "2027-08-01"),
    ("s18", "2027-09-01"), ("s13", "2027-10-01"), ("s19", "2027-11-01"), ("s20", "2028-03-01"),
]
PAIRS = PAIRS_STRESS if SCENARIO == "stress" else PAIRS_BASE
FILE = DATA / "pit_questions.jsonl"

PROMPT = ("Use the business rules that were in force on {date}, not today's rules. "
          "Today is {today}. {question}")


def note_on(date):
    """The last note written on or before the date."""
    d = datetime.date.fromisoformat(date)
    return max([n for n in range(1, N_NOTES + 1) if note_date(n) <= d] or [0])


def eras():
    """(label, note number) for each period between rule changes, oldest first."""
    out = [("rules_before_" + note_date(1).isoformat(), 0)]
    for n, _, change, _ in EVENTS:
        if change:
            out.append(("rules_from_" + note_date(n).isoformat(), n))
    return out


def wrong_sqls(fn, rules, n):
    """SQL for the question under the rules of every other period, and under today's rules
    for one rule at a time. Labels start with current or other_date. Drops SQL equal to the gold."""
    gold, now = fn(state_at(n)), state_at(N_NOTES)
    out = {"current": fn(now)}
    for key in rules:
        out[f"current:{key}"] = fn({**state_at(n), key: now[key]})
    for label, m in eras():
        out[f"other_date:{label}"] = fn(state_at(m))
    seen, clean = {gold}, {}
    for label, sql in out.items():
        if sql not in seen:
            seen.add(sql)
            clean[label] = sql
    return clean


def build():
    rule_days = {note_date(n).isoformat() for n, _, _, _ in EVENTS}
    tmpl = {t[0]: t for t in TEMPLATES}
    today = note_date(N_NOTES).isoformat()
    rows = []
    for qid, date in PAIRS:
        assert date not in rule_days, f"{date} has a rule note on it"
        _, text, rules, fn = tmpl[qid]
        n = note_on(date)
        gold = fn(state_at(n))
        rows.append({"id": f"pit-{qid}-{date}", "snapshot": N_NOTES, "qid": qid, "as_of": date,
                     "as_of_note": n, "control": gold == fn(state_at(N_NOTES)),
                     "question": PROMPT.format(date=date, today=today, question=text),
                     "rules": rules, "gold_sql": gold, "stale_sql": wrong_sqls(fn, rules, n)})
    return rows


def write():
    rows = build()
    FILE.write_text("\n".join(json.dumps(r) for r in rows) + "\n", encoding="utf-8")
    ctrl = sum(r["control"] for r in rows)
    print(f"{len(rows)} point-in-time questions ({ctrl} controls) in {FILE}")
    for r in rows:
        print(f"  {r['id']} note<={r['as_of_note']:4d} control={r['control']} "
              f"wrong_variants={len(r['stale_sql'])}")


if __name__ == "__main__":
    write()
