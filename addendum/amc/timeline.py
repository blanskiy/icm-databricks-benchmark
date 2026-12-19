"""Addendum D (AMC): the synthetic project-notes folder that grows from 1 to 200 notes.

A small analytics team keeps notes for its data agent. Most notes are noise: run logs,
meetings, access requests, one-off lists. Sixteen notes change a business rule, propose a
change, or reject a proposal. The rule state after note N is what a correct answer must use.

Everything is seeded, so the folder is the same on every machine.

    python -m addendum.amc.timeline          # writes addendum/amc/notes/0001-....md
"""

import datetime
import os
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent
NOTES = HERE / "notes"
N_NOTES = 200
SEED = 20261218

# Rule state before any note: the same as icm/reference/*.md.
BASE = {
    "fy_offset": 11,                       # FY N = YEAR(ADD_MONTHS(ship, 11)) -> starts 1 Feb
    "net_excludes_returns": True,
    "express": ("AIR", "REG AIR"),
    "priority_bal": 5000,
    "priority_segments": ("BUILDING", "MACHINERY"),
    "emea": ("EUROPE", "MIDDLE EAST", "AFRICA"),
    "late_grace_days": 0,
    "money_decimals": 2,
}

# (note number, slug, {rule changes}, body). Notes with {} change nothing (proposals, rejections).
EVENTS = [
    (12, "finance-sync-fiscal-year", {"fy_offset": 9},
     "Attendees: Dana (finance), Raj (data).\n\n"
     "- Decision: the fiscal year now starts on 1 April, not 1 February.\n"
     "  FY1995 runs from 1994-04-01 to 1995-03-31. This replaces the February rule in metrics.md.\n"
     "- Applies to every fiscal-year question from today. Calendar-year questions do not change.\n"
     "- Raj will update the board deck before Friday."),
    (22, "sales-ops-express", {"express": ("AIR", "REG AIR", "FOB")},
     "Attendees: Mia (sales ops), Raj.\n\n"
     "- Decision: ship mode FOB now counts as express shipping, next to AIR and REG AIR.\n"
     "  Reason: FOB lines go by the premium carrier since the new contract.\n"
     "- Standard shipping is everything else, as before."),
    (38, "finance-net-revenue", {"net_excludes_returns": False},
     "Attendees: Dana, Omar (controller), Raj.\n\n"
     "- Decision: net revenue now INCLUDES returned lines. Returns are booked as a separate\n"
     "  reserve, so the net revenue metric no longer filters `l_returnflag = 'R'` out.\n"
     "- Net revenue is still `SUM(l_extendedprice * (1 - l_discount))`, now over all lines.\n"
     "- Gross revenue does not change."),
    (47, "sales-ops-express-revert", {"express": ("AIR", "REG AIR")},
     "Attendees: Mia, Raj.\n\n"
     "- The FOB change from note 0022 is reverted. The carrier contract fell through.\n"
     "- Express shipping is back to AIR and REG AIR only."),
    (63, "account-mgmt-priority", {"priority_bal": 7000},
     "Attendees: Lee (account management), Raj.\n\n"
     "- Decision: priority accounts now need an account balance over 7,000 (was 5,000).\n"
     "  Segments stay BUILDING and MACHINERY.\n"
     "- Lee will tell the account managers."),
    (78, "regional-review-emea", {"emea": ("EUROPE", "MIDDLE EAST")},
     "Attendees: Sofia (regional sales), Dana, Raj.\n\n"
     "- Decision: AFRICA leaves EMEA and becomes its own region group, named Africa.\n"
     "  EMEA is now EUROPE and MIDDLE EAST only. Americas and APAC do not change.\n"
     "- Reports that list region groups now show four groups."),
    (88, "finance-proposal-january", {},
     "Attendees: Dana, Omar.\n\n"
     "- Proposal from Omar: move the fiscal year start to 1 January to match the parent company.\n"
     "- Not decided. Dana wants to check the audit impact first. Keep the current rule for now."),
    (97, "finance-proposal-january-rejected", {},
     "Attendees: Dana, Omar, Raj.\n\n"
     "- The 1 January fiscal-year proposal from note 0088 is rejected. The audit cost is too high.\n"
     "- No change: the fiscal year still starts on 1 April."),
    (110, "sales-ops-express-air-only", {"express": ("AIR",)},
     "Attendees: Mia, Raj.\n\n"
     "- Decision: express shipping is now AIR only. REG AIR moves to standard, because it\n"
     "  now runs on the regular schedule.\n"
     "- Old express reports will be restated."),
    (125, "ops-late-grace", {"late_grace_days": 2},
     "Attendees: Ken (operations), Raj.\n\n"
     "- Decision: a line is late only if it is received MORE than 2 days after the commit date.\n"
     "  SQL: `l_receiptdate > DATE_ADD(l_commitdate, 2)`. Before, any day after commit was late.\n"
     "- On-time rate follows the same rule."),
    (140, "finance-proposal-july", {},
     "Attendees: Dana, Omar.\n\n"
     "- Proposal: the fiscal year should start on 1 July after the merger.\n"
     "- Waiting for board approval. Do not change reports yet."),
    (150, "board-approves-july", {"fy_offset": 6},
     "Attendees: Dana, Raj.\n\n"
     "- The board approved the 1 July fiscal year from note 0140.\n"
     "  From today FY1995 runs from 1994-07-01 to 1995-06-30.\n"
     "- This replaces the 1 April rule."),
    (163, "finance-net-revenue-revert", {"net_excludes_returns": True},
     "Attendees: Dana, Omar, Raj.\n\n"
     "- Decision: the auditors rejected the returns reserve. Net revenue EXCLUDES returned lines\n"
     "  again (`l_returnflag <> 'R'`), as in the original metrics.md.\n"
     "- This reverses the change in note 0038."),
    (170, "account-mgmt-priority-auto", {"priority_bal": 8000,
                                         "priority_segments": ("BUILDING", "MACHINERY", "AUTOMOBILE")},
     "Attendees: Lee, Raj.\n\n"
     "- Decision: priority accounts are now customers with an account balance over 8,000\n"
     "  in segment BUILDING, MACHINERY or AUTOMOBILE.\n"
     "- Replaces the 7,000 rule."),
    (185, "finance-whole-dollars", {"money_decimals": 0},
     "Attendees: Dana, Raj.\n\n"
     "- Decision: money amounts are now rounded to whole dollars (0 decimals) in every answer.\n"
     "- Rates keep 4 decimals."),
    (192, "ops-late-grace-3", {"late_grace_days": 3},
     "Attendees: Ken, Raj.\n\n"
     "- Decision: the late grace period is now 3 days, not 2.\n"
     "  SQL: `l_receiptdate > DATE_ADD(l_commitdate, 3)`."),
]

SCENARIO = os.environ.get("AMC_SCENARIO", "base")
if SCENARIO == "stress":  # 600 notes, 16 rules: see stress_timeline.py
    from addendum.amc.stress_timeline import BASE, EVENTS, N_NOTES, NOTES, SEED  # noqa: F811

PEOPLE = ["Raj", "Dana", "Mia", "Lee", "Sofia", "Ken", "Omar", "Priya", "Tom", "Ana"]

NOISE = {
    "run-log": [
        "Nightly revenue job ran in {m} minutes. {r} rows written. No errors.",
        "The warehouse auto-stopped after {m} minutes idle, as configured.",
        "Retry on the orders extract succeeded on the second try. Cause: a network blip.",
        "Row counts match the source for lineitem, orders and customer.",
        "Job cost today: about {d} DBU. Within the daily limit.",
        "One query timed out at {m} minutes. It was a test query, not a scheduled job.",
        "Data quality check passed: no null ship dates, no negative prices.",
    ],
    "standup": [
        "{p1} is working on the regional dashboard layout.",
        "{p2} is out on Friday. {p1} covers the morning checks.",
        "We agreed to keep standups to 15 minutes.",
        "{p1} asked about the new laptop policy. Not our topic; sent to IT.",
        "The demo for the sales team moved to next Tuesday.",
        "{p2} will pair with {p1} on the SQL style guide.",
        "Reminder: tag every query in the shared folder with an owner.",
    ],
    "access": [
        "{p1} asked for read access to samples.tpch. Granted through the analysts group.",
        "{p2} asked for write access to the gold schema. Denied: read-only for analysts.",
        "Audit log review done. No unusual access this week.",
        "Service principal for the dashboard was rotated. Old secret disabled.",
    ],
    "one-off": [
        "Marketing pulled a list of customers with a balance over {b:,} for a campaign. "
        "This is a one-off list. It does NOT change the priority account rule.",
        "Sales asked if SHIP could count as express. No decision. Keep the current rule.",
        "A partner asked for revenue in euros. We do not convert currency. Answer in dollars.",
        "Someone used calendar year where fiscal year was meant in a slide. Slide fixed. "
        "No rule change.",
        "Finance asked for a one-time report with 3 decimals for an audit sample. "
        "The normal rounding rule does not change.",
        "Regional team asked whether Egypt belongs to MIDDLE EAST or AFRICA. "
        "We follow the nation table as it is.",
    ],
    "question": [
        "Q from {p1}: what does AOV mean? Answered with the definition in metrics.md.",
        "Q from {p2}: is the region the customer's or the supplier's? Customer's, per rules.md.",
        "Q from {p1}: why do two dashboards differ? One used ship date, one order date. Explained.",
        "Q from {p2}: can we show top 10 nations? Yes, order by metric, ties by key.",
        "Q from {p1}: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.",
    ],
    "planning": [
        "Next quarter we want a forecast view. No dates yet.",
        "We may move the nightly job to 2 AM. To be discussed.",
        "Idea: add a data dictionary page. {p1} will draft it.",
        "Backlog grooming done. {k} items closed, {k2} new.",
        "We will review the alerting thresholds next month.",
    ],
}

TITLES = {"run-log": "Run log", "standup": "Standup", "access": "Access requests",
          "one-off": "Ad hoc requests", "question": "Questions from users",
          "planning": "Planning"}


def note_date(n):
    """Working days from Monday 2026-01-05."""
    d = datetime.date(2026, 1, 5)
    count = 1
    while count < n:
        d += datetime.timedelta(days=1)
        if d.weekday() < 5:
            count += 1
    return d


def noise_note(rng, n):
    kind = rng.choice(list(NOISE))
    p1, p2 = rng.sample(PEOPLE, 2)
    lines = rng.sample(NOISE[kind], k=min(len(NOISE[kind]), rng.randint(3, 5)))
    extra = rng.choice([k for k in NOISE if k != kind])
    lines.append(rng.choice(NOISE[extra]))
    fill = {"p1": p1, "p2": p2, "m": rng.randint(3, 48), "r": rng.randint(100_000, 6_000_000),
            "d": rng.randint(2, 30), "b": rng.choice([4000, 6000, 6500, 9000]),
            "k": rng.randint(2, 9), "k2": rng.randint(1, 6)}
    body = "\n".join("- " + s.format(**fill) for s in lines)
    return kind, f"Attendees: {p1}, {p2}.\n\n{body}\n\n{job_table(rng)}"


JOBS = ["revenue_daily", "orders_extract", "customer_sync", "late_lines_report", "region_rollup",
        "returns_check", "priority_list", "dq_checks", "dashboard_refresh", "express_kpis"]


def job_table(rng):
    """A small run table, like the ones the team pastes from the job UI. No rules in it."""
    rows = ["| Job | Status | Minutes | Rows | DBU |", "| --- | --- | --- | --- | --- |"]
    for job in rng.sample(JOBS, k=rng.randint(4, 7)):
        status = rng.choices(["OK", "OK", "OK", "RETRY OK", "SKIPPED"], k=1)[0]
        rows.append(f"| {job} | {status} | {rng.randint(1, 40)} | {rng.randint(0, 9_000_000):,} "
                    f"| {rng.uniform(0.2, 9.5):.1f} |")
    return "Job runs:\n\n" + "\n".join(rows)


def build():
    """All notes as [(number, file name, text)], oldest first."""
    rng = random.Random(SEED)
    events = {n: (slug, body) for n, slug, _, body in EVENTS}
    notes = []
    for n in range(1, N_NOTES + 1):
        date = note_date(n).isoformat()
        if n in events:
            slug, body = events[n]
            title = slug.replace("-", " ").capitalize()
        else:
            slug, body = noise_note(rng, n)
            title = TITLES[slug]
        name = f"{n:04d}-{slug}.md"
        notes.append((n, name, f"# {title}, {date}\n\n{body}\n"))
    return notes


def state_at(n):
    """Rule state after note n (0 = only the reference files)."""
    s = dict(BASE)
    for num, _, change, _ in EVENTS:
        if num <= n:
            s.update(change)
    return s


def history(key, n):
    """Every value the rule had up to note n, oldest first, no repeats."""
    vals = [BASE[key]]
    for num, _, change, _ in EVENTS:
        if num <= n and key in change and change[key] not in vals:
            vals.append(change[key])
    return vals


def write():
    NOTES.mkdir(parents=True, exist_ok=True)
    for old in NOTES.glob("*.md"):
        old.unlink()
    total = 0
    for _, name, text in build():
        (NOTES / name).write_text(text, encoding="utf-8")
        total += len(text)
    print(f"{N_NOTES} notes, about {total // 4} tokens (chars/4) in {NOTES}")


if __name__ == "__main__":
    write()
