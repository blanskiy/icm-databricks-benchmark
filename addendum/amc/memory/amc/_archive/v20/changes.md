# Changes in checkpoint v20

Risk: **review**

Rolls up 10 files, through 0200. checkpoint.md is about 1252 of 3000 tokens.

## Added (0)
- none

## Changed (1)
- F060: was 'Late lines: a line is late only if it is received MORE than 2 days after the commit date (ops decision 2026-06-26, Ken/Raj). SQL: l_receiptdate > DATE_ADD(l_commitdate, 2). Before 2026-06-26, any receipt day after the commit date counted as late. The on-time rate follows the same rule.', now 'Late lines: a line is late only if it is received MORE than 3 days after the commit date (ops decision 2026-09-29, Ken/Raj). SQL: l_receiptdate > DATE_ADD(l_commitdate, 3). This replaces the 2-day grace rule (in force 2026-06-26 to 2026-09-28, SQL DATE_ADD(l_commitdate, 2)). Before 2026-06-26, any receipt day after the commit date counted as late. The on-time rate follows the same rule.' (0125-ops-late-grace.md, 0192-ops-late-grace-3.md)

## Superseded (0)
- none

## Dropped (9)
- F102: Ad hoc requests 2026-09-28: SHIP-as-express asked again (no decision), marketing one-off list over 6,500 (no rule change), euro request (answer in dollars). Job runs routine.. Why: routine, no lasting effect
- F103: Planning 2026-09-30: alerting thresholds review, data dictionary page, 2 AM nightly job and SHIP-as-express are still undecided. Backlog grooming done.. Why: routine, no lasting effect
- F104: Ad hoc requests 2026-10-01: Egypt follows the nation table, marketing one-off list over 9,000 (no rule change), SHIP-as-express no decision.. Why: routine, no lasting effect
- F105: Run log 2026-10-02: job cost, row counts and data quality checks fine; orders extract retry succeeded; read access to samples.tpch granted to Tom through the analysts group.. Why: routine, no lasting effect
- F106: Ad hoc requests 2026-10-05: marketing one-off list over 6,000 (no rule change), SHIP-as-express no decision, euro request (answer in dollars), calendar/fiscal year slide fixed, one-time 3-decimal finance audit report (normal rounding rule unchanged).. Why: routine, no lasting effect
- F107: Ad hoc requests 2026-10-06: calendar/fiscal year slide fixed, euro request (answer in dollars), SHIP-as-express no decision, Egypt follows the nation table.. Why: routine, no lasting effect
- F108: Access requests 2026-10-07: Priya's write access to gold denied, Ken's read access to samples.tpch granted, service principal rotated, owner tagging reminder.. Why: routine, no lasting effect
- F109: Access requests 2026-10-08: Priya's read access to samples.tpch granted, Lee's write access to gold denied, Egypt follows the nation table.. Why: routine, no lasting effect
- F110: Run log 2026-10-09: job cost within limit, row counts match, test query timed out, orders extract retry succeeded; moving the nightly job to 2 AM still to be discussed.. Why: routine, no lasting effect
