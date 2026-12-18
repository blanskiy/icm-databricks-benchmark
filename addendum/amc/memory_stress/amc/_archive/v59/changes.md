# Changes in checkpoint v59

Risk: **review**

Rolls up 10 files, through 0590. checkpoint.md is about 1622 of 2000 tokens.

## Added (1)
- F397: A late line is a line received MORE than 1 day after the commit date (grace of 1 day), decided by ops, note dated 2028-04-07. SQL: l_receiptdate > DATE_ADD(l_commitdate, 1). The on-time rate follows the same rule. Replaces the 3-day grace (ops, 2027-09-10); before that 2 days (ops, 2026-07-31). (0590-ops-late-grace-1.md)

## Changed (0)
- none

## Superseded (1)
- F293: A line is late only if received MORE than 3 days after the commit date (grace of 3 days), decided by ops, note dated 2027-09-10. SQL: l_receiptdate > DATE_ADD(l_commitdate, 3). The on-time rate follows the same rule. Replaces the 2-day grace (ops, 2026-07-31). Replaced by F397. Why: Ops decision of 2028-04-07 reduced the late grace from 3 days to 1 day.

## Dropped (9)
- F388: Routine user questions (dashboard date basis, customer region, top 10 nations), job-run table, and a possible 2 AM move of the nightly job still to be discussed. No lasting effect.. Why: routine, no lasting effect
- F389: Planning note: backlog grooming, possible 2 AM nightly job move to be discussed, forecast view wanted next quarter with no dates, orders extract retry succeeded after a network blip.. Why: routine, no lasting effect
- F390: Ad hoc requests: one-time 3-decimal audit report, euro request answered in dollars, one-off marketing list over 4,000, calendar-year slide fixed, Egypt follows nation table. No rule change.. Why: routine, no lasting effect
- F391: Standup: regional dashboard layout work, sales demo moved, laptop policy sent to IT, region is the customer's per rules.md.. Why: routine, no lasting effect
- F392: Ad hoc requests: one-off marketing list over 4,000, Egypt follows nation table, euro request answered in dollars, one-time 3-decimal audit report, calendar-year slide fixed, gross margin follows net revenue. No rule change.. Why: routine, no lasting effect
- F393: Standup: sales demo moved, SQL style guide pairing, morning check coverage, calendar-year slide fixed with no rule change.. Why: routine, no lasting effect
- F394: Planning: backlog grooming, possible 2 AM nightly job move to be discussed, alerting threshold review next month, data dictionary page idea, forecast view with no dates, orders extract retry succeeded.. Why: routine, no lasting effect
- F395: Access: write access to gold denied (read-only for analysts), read access to samples.tpch granted through the analysts group, audit log review clean, warehouse auto-stop as configured.. Why: routine, no lasting effect
- F396: Questions: top 10 nations ordered by metric with ties by key, AOV defined in metrics.md, gross margin follows net revenue, euro request answered in dollars.. Why: routine, no lasting effect
