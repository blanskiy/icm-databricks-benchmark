# Changes in checkpoint v15

Risk: **low**

Rolls up 10 notes, through 0150. 10 ops. Topics touched: late_lines. checkpoint.md is about 1239 of 2000 tokens.

## New topics (0)
- none

## Added (1)
- F0034 late_lines/late_definition: Late line = l_receiptdate > DATE_ADD(l_commitdate, 2), i.e. received MORE than 2 days after commit date (SQL: l_receiptdate > DATE_ADD(l_commitdate, 2)). On-time rate follows the same rule. Decided 2026-07-31. (0150-ops-late-grace-2.md)

## Updated (0)
- none

## Dropped (0)
- none

## Skipped notes (9)
- 0141-question.md: User Q&A and job stats. Restates existing rules (date basis, gross margin follows net revenue). AOV definition is in metrics.md, not in these notes.
- 0142-question.md: Q&A and job stats. Restates existing rules (top-N ties, customer region, date basis, gross margin). No new rule.
- 0143-standup.md: Standup logistics, laptop policy, staffing, job cost. Nothing lasting for business rules.
- 0144-run-log.md: Run log. Egypt mapping restated as 'follow nation table as it is', already recorded in region_groups.egypt. No change.
- 0145-standup.md: Standup and job stats. Nothing lasting.
- 0146-run-log.md: Run log and routine DQ checks. Nothing lasting.
- 0147-access.md: Dashboard SP rotation and gold-schema denial already recorded. Lee is already in the analysts group list in access.samples_tpch. No new access fact.
- 0148-run-log.md: Run log. Nightly job move to 2 AM is still undiscussed/undecided; proposal.nightly_job_time stays unchanged. Nothing else lasting.
- 0149-run-log.md: Run log, test query timeout, routine retry. Nothing lasting.
