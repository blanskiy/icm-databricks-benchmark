# Changes in checkpoint v44

Risk: **review**

Rolls up 10 notes, through 0440. 10 ops. Topics touched: late_lines. checkpoint.md is about 1032 of 2000 tokens.

## New topics (0)
- none

## Added (0)
- none

## Updated (1)
- late_lines/late_line: was 'Late line: l_receiptdate > DATE_ADD(l_commitdate, 2), i.e. received MORE than 2 days after the commit date. On-time rate follows the same rule (on-time = NOT late). Decision 2026-07-31 (Ops).' [F0021], now 'Late line: l_receiptdate > DATE_ADD(l_commitdate, 3), i.e. received MORE than 3 days after the commit date. On-time rate follows the same rule (on-time = NOT late). Decision 2027-09-10 (Ops); was 2 days before.' [F0035]. Why: Ops decided the late grace period is now 3 days instead of 2. (0440-ops-late-grace-3.md)

## Dropped (0)
- none

## Skipped notes (9)
- 0431-standup.md: Routine standup and job runs; nothing lasting.
- 0432-standup.md: Routine standup. The samples.tpch read access is already in the ledger (samples_tpch_access).
- 0433-planning.md: Backlog and ideas only. The 2 AM job move is undecided, and there are no rule changes.
- 0434-run-log.md: Routine run log. The gold schema write denial is already in the ledger (gold_schema_access).
- 0435-question.md: User Q&A and job runs; no rule changes.
- 0436-question.md: User Q&A and job runs; no rule changes.
- 0437-one-off.md: SHIP express is still undecided and the current rule is kept. The 3-decimal report, the over-9,000 marketing list, Egypt, euros and samples.tpch access are one-offs or already covered.
- 0438-one-off.md: One-off requests and a slide fix; no rule changes. SHIP express is still undecided.
- 0439-question.md: User Q&A and job runs; no rule changes.
