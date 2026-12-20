# Changes in checkpoint v56

Risk: **review**

Rolls up 10 notes, through 0560. 9 ops. Topics touched: priority_accounts, team_ops. checkpoint.md is about 1598 of 2000 tokens.

## New topics (0)
- none

## Added (0)
- none

## Updated (4)
- team_ops/gold_schema_access: was 'Analysts have read-only access to the gold schema. Write access was denied (Omar 2027-02-15, Dana 2027-02-24 re-denied, Priya 2028-02-08).' [F0071], now 'Analysts have read-only access to the gold schema. Write access was denied (Omar 2027-02-15, Dana 2027-02-24 re-denied, Priya 2028-02-08, Ana 2028-02-16, 2028-02-22 and 2028-02-24, Sofia 2028-02-23).' [F0072]. Why: More write-access denials; the analysts stay read-only. (0553-access.md, 0557-standup.md, 0558-access.md, 0559-access.md)
- team_ops/samples_tpch_access_ana: was 'Ana was granted read access to samples.tpch through the analysts group (re-confirmed 2026-10-07, 2027-10-06).' [F0058], now 'Ana was granted read access to samples.tpch through the analysts group (re-confirmed 2026-10-07, 2027-10-06, 2028-02-23).' [F0073]. Why: Read access granted again on 2028-02-23. (0558-access.md)
- team_ops/samples_tpch_access_sofia: was 'Sofia was granted read access to samples.tpch through the analysts group (re-confirmed 2027-07-15, 2027-10-29, 2028-01-11). Write access to the gold schema was denied for Dana and for Sofia (read-only for analysts).' [F0066], now 'Sofia was granted read access to samples.tpch through the analysts group (re-confirmed 2027-07-15, 2027-10-29, 2028-01-11, 2028-02-24). Write access to the gold schema was denied for Dana and for Sofia (read-only for analysts).' [F0074]. Why: Read access granted again on 2028-02-24. (0559-access.md)
- priority_accounts/priority_account_def: was 'Priority account: c_acctbal > 8000 (raised from 7000) AND c_mktsegment IN ('BUILDING','MACHINERY','AUTOMOBILE').' [F0046], now 'Priority account: c_acctbal > 8000 AND c_mktsegment IN ('BUILDING','AUTOMOBILE'). MACHINERY removed from the priority segments (decided 2028-02-25).' [F0075]. Why: Decision: MACHINERY leaves the priority segments. (0560-accounts-priority-no-machinery.md)

## Dropped (0)
- none

## Skipped notes (5)
- 0551-standup.md: Routine standup and job runs, nothing lasting.
- 0552-one-off.md: One-off marketing list, no decision on SHIP as express, currency and fiscal year rules unchanged.
- 0554-question.md: Q&A that restates existing rules; the one-off list does not change the priority account rule.
- 0555-planning.md: Planning chatter; the nightly job move is only a proposal already on file, and there is no decision on SHIP as express.
- 0556-run-log.md: Routine run log.
