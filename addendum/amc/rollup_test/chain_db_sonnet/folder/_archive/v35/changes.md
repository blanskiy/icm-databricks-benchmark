# Changes in checkpoint v35

Risk: **low**

Rolls up 10 notes, through 0350. 10 ops. Topics touched: none. checkpoint.md is about 1281 of 2000 tokens.

## New topics (0)
- none

## Added (0)
- none

## Updated (0)
- none

## Dropped (0)
- none

## Skipped notes (10)
- 0341-access.md: Priya's read access is already in samples_tpch_access. Dana's write request was denied, which matches gold_schema_access (read-only). The rest is routine job and audit noise.
- 0342-run-log.md: Routine run log: a retry, data quality passes and job stats. No rule or lasting fact.
- 0343-access.md: Mia's read access is already recorded. Priya's write request was denied, which matches gold_schema_access. The rest is routine.
- 0344-one-off.md: Ad hoc requests with no rule change: the 3-decimal report is one-time, no currency conversion (already in currency), SHIP as express was not decided, no fiscal-year change, and the Egypt question was left to the nation table.
- 0345-service-urgent-claim.md: Confirms that '2-HIGH' is not urgent. This matches the existing urgent_order rule, so nothing changes.
- 0346-access.md: Tom's read access is already recorded. Lee's write request was denied, which matches gold_schema_access. The rest is routine.
- 0347-planning.md: The 2 AM nightly job move is still undecided and already recorded as proposal.nightly_job_time. The rest is routine planning and a metrics.md pointer.
- 0348-planning.md: The 2 AM proposal is still open and already recorded. The top 10 ordering matches the existing top_n_ordering rule.
- 0349-run-log.md: Routine run log: warehouse auto-stop, a retry, a test query timeout and passing checks. Nothing lasting.
- 0350-run-log.md: Routine run log. The gross margin answer just points to net revenue and metrics.md, so no new rule.
