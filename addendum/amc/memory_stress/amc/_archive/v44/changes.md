# Changes in checkpoint v44

Risk: **review**

Rolls up 10 files, through 0440. checkpoint.md is about 1420 of 2000 tokens.

## Added (1)
- F293: A line is late only if received MORE than 3 days after the commit date (grace of 3 days), decided by ops, note dated 2027-09-10. SQL: l_receiptdate > DATE_ADD(l_commitdate, 3). The on-time rate follows the same rule. Replaces the 2-day grace (ops, 2026-07-31). (0440-ops-late-grace-3.md)

## Changed (0)
- none

## Superseded (1)
- F118: A line is late only if received MORE than 2 days after the commit date (grace of 2 days), decided by ops on 2026-07-31. SQL: l_receiptdate > DATE_ADD(l_commitdate, 2). The on-time rate follows the same rule. Replaced by F293. Why: Ops decided on 2027-09-10 to raise the late grace period from 2 to 3 days.

## Dropped (9)
- F284: Standup 2027-08-30: routine items (standup length, SQL style guide pairing, demo date, query owner tags, job runs).. Why: routine, no lasting effect
- F285: Standup 2027-08-31: routine items and a read-access grant to samples.tpch through the analysts group.. Why: routine, no lasting effect
- F286: Planning 2027-09-01: backlog grooming, ideas, job runs.. Why: routine, no lasting effect
- F287: Run log 2027-09-02: row counts, retry, cost, and a denied write-access request to gold.. Why: routine, no lasting effect
- F288: Questions 2027-09-03: gross margin follows net revenue, AOV, date basis, customer region, top-N ties; all existing rules.. Why: routine, no lasting effect
- F289: Questions 2027-09-06: date basis, AOV, top-N nations; all existing rules.. Why: routine, no lasting effect
- F290: Ad hoc 2027-09-07: reconfirmed SHIP not express (no decision), 3-decimal audit report one-off, 9,000 marketing list one-off, Egypt follows nation table, no currency conversion, samples.tpch read grant.. Why: reconfirmation of existing rules, no lasting effect
- F291: Ad hoc 2027-09-08: calendar vs fiscal year slide fixed (no rule change), 9,000 list one-off, Egypt unchanged, SHIP not express, rounding unchanged.. Why: reconfirmation of existing rules, no lasting effect
- F292: Questions 2027-09-09: top 10 nations, customer region, date basis; all existing rules.. Why: routine, no lasting effect
