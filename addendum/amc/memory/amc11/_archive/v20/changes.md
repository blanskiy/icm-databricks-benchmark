# Changes in checkpoint v20

Risk: **review**

Rolls up 10 notes, through 0200. 10 ops. Topics touched: late_lines. checkpoint.md is about 966 of 3000 tokens.

## New topics (0)
- none

## Added (0)
- none

## Updated (1)
- late_lines/definition: was 'A line is late only if it is received MORE than 2 days after the commit date. SQL: l_receiptdate > DATE_ADD(l_commitdate, 2). Before 2026-06-26, any day after commit counted as late. The on-time rate follows the same rule: on-time = NOT late under this definition.' [F0014], now 'A line is late only if it is received MORE than 3 days after the commit date. SQL: l_receiptdate > DATE_ADD(l_commitdate, 3). Grace period was 2 days before 2026-09-29, and before 2026-06-26 any day after commit counted as late. The on-time rate follows the same rule: on-time = NOT late under this definition.' [F0021]. Why: Ops decided 2026-09-29 that the late grace period is now 3 days instead of 2. (0192-ops-late-grace-3.md)

## Dropped (0)
- none

## Skipped notes (9)
- 0191-one-off.md: One-off marketing list (balance over 6,500) does not change the priority rule; SHIP express question undecided; currency rule unchanged; job table is routine.
- 0193-planning.md: Planning chatter, undecided ideas, SHIP express question with no decision, routine job table.
- 0194-one-off.md: Egypt follows nation table (already recorded), one-off marketing list does not change rule, SHIP undecided, routine jobs.
- 0195-run-log.md: Routine run log; samples.tpch read access via analysts group already recorded.
- 0196-one-off.md: One-off lists and one-time 3-decimal report do not change rules; no decisions; routine jobs.
- 0197-one-off.md: No rule changes: calendar vs fiscal slide fix, currency, SHIP undecided, Egypt per nation table already recorded.
- 0198-access.md: Access facts (read-only gold, samples.tpch via analysts) already in ledger; the rest is routine.
- 0199-access.md: Access decisions already recorded in ledger; Egypt per nation table already recorded; routine jobs.
- 0200-run-log.md: Routine run log; the 2 AM job move is only an undecided idea.
