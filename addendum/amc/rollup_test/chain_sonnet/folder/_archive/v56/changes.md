# Changes in checkpoint v56

Risk: **review**

Rolls up 10 notes, through 0560. 10 ops. Topics touched: priority_accounts. checkpoint.md is about 1114 of 2000 tokens.

## New topics (0)
- none

## Added (0)
- none

## Updated (1)
- priority_accounts/priority_account_rule: was 'Priority account: c_acctbal > 8000 AND c_mktsegment IN ('BUILDING','MACHINERY','AUTOMOBILE'). Balance threshold was 7,000 before (5,000 earlier); AUTOMOBILE segment added.' [F0064], now 'Priority account: c_acctbal > 8000 AND c_mktsegment IN ('BUILDING','AUTOMOBILE'). MACHINERY removed from priority segments. Balance threshold was 7,000 before (5,000 earlier).' [F0097]. Why: Decision: MACHINERY leaves the priority segments. (0560-accounts-priority-no-machinery.md)

## Dropped (0)
- none

## Skipped notes (9)
- 0551-standup.md: Routine standup and job runs, no rule change.
- 0552-one-off.md: One-off marketing list (balance over 6,000) does not change the priority rule; currency and SHIP express rules unchanged; no decision.
- 0553-access.md: Routine access denial already covered by gold_schema_access; rotation and audit notes are not lasting.
- 0554-question.md: Q&A restating existing rules; one-off list (balance over 6,500) does not change the priority rule.
- 0555-planning.md: Planning ideas with no decisions; SHIP express question undecided, current rule kept.
- 0556-run-log.md: Routine run log, no lasting facts.
- 0557-standup.md: Routine standup; write access denial already covered by gold_schema_access.
- 0558-access.md: Routine access: read grant and write denial already covered by existing access facts.
- 0559-access.md: Routine access: read grant and write denial already covered by existing access facts; currency rule unchanged.
