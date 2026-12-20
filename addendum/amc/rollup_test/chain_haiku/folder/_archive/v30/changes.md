# Changes in checkpoint v30

Risk: **review**

Rolls up 10 notes, through 0300. 10 ops. Topics touched: priority_accounts. checkpoint.md is about 1470 of 2000 tokens.

## New topics (0)
- none

## Added (0)
- none

## Updated (1)
- priority_accounts/definition: was 'Priority account = customer with c_acctbal > 7000 (SQL: c_acctbal > 7000) AND c_mktsegment IN ('BUILDING','MACHINERY'). Decided 2026-05-08; replaces the old 5000 threshold.' [F0027], now 'Priority account = customer with c_acctbal > 8000 (SQL: c_acctbal > 8000) AND c_mktsegment IN ('BUILDING','MACHINERY','AUTOMOBILE'). Decided 2027-02-26; replaces the 2026-05-08 rule (balance > 7000, segments BUILDING and MACHINERY only).' [F0046]. Why: Decision recorded in 0300: threshold raised to 8000 and AUTOMOBILE added to the segment list. (0300-accounts-priority-8000.md)

## Dropped (0)
- none

## Skipped notes (9)
- 0291-access.md: Routine access and job notes. Dashboard secret rotation, gold write denial, samples.tpch grant (Dana, already listed) and SHIP-as-express 'no decision' are already in the ledger.
- 0292-run-log.md: Routine run log. The 2 AM job move is still an undecided proposal (proposal.nightly_job_time), so no change.
- 0293-one-off.md: Ad hoc requests. The balance over 9,000 list is a one-off that does not change the priority rule; currency and dashboard-rotation facts are already recorded.
- 0294-standup.md: Staffing and scheduling only. Nothing lasting for the data rules.
- 0295-question.md: Q&A restating existing rules: date-basis explanation, top-N ordering with ties by key, customer-based region. All already in the ledger.
- 0296-standup.md: Routine standup, demo date and laptop policy. Nothing lasting.
- 0297-run-log.md: Routine run log. Currency rule (no conversion) already recorded.
- 0298-access.md: Access requests: gold write denied (already recorded), Tom's samples.tpch read granted (Tom already in the analysts list). Forecast view has no dates.
- 0299-question.md: Q&A restating existing rules: gross margin follows net revenue, date-basis explanation, customer-based region. AOV is defined in metrics.md, not in this ledger's scope.
