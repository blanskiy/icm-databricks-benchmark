# Changes in checkpoint v56

Risk: **review**

Rolls up 10 notes, through 0560. 10 ops. Topics touched: priority_accounts. checkpoint.md is about 1229 of 2000 tokens.

## New topics (0)
- none

## Added (0)
- none

## Updated (1)
- priority_accounts/priority_account: was 'Priority account: c_acctbal > 8000 AND c_mktsegment IN ('BUILDING','MACHINERY','AUTOMOBILE'). Before 2027-02-26 it was c_acctbal > 7000 AND segment IN ('BUILDING','MACHINERY'). One-off marketing lists with other balances do not change this rule.' [F0029], now 'Priority account: c_acctbal > 8000 AND c_mktsegment IN ('BUILDING','AUTOMOBILE'). MACHINERY removed from priority segments (decision 2028-02-25). Before that: segments BUILDING, MACHINERY, AUTOMOBILE (AUTOMOBILE added 2027-02-26; balance was > 7000 with BUILDING, MACHINERY). One-off marketing lists with other balances do not change this rule.' [F0046]. Why: Decision removes MACHINERY from the priority segments. (0560-accounts-priority-no-machinery.md)

## Dropped (0)
- none

## Skipped notes (9)
- 0551-standup.md: Routine standup: schedule, job runs, no rule change.
- 0552-one-off.md: One-off marketing list (balance over 6,000) does not change the priority rule; currency, SHIP express and calendar-year items are already covered or undecided.
- 0553-access.md: Routine access/audit note; gold schema write denial already recorded.
- 0554-question.md: User Q&A and a one-off marketing list (balance over 6,500); no rule change.
- 0555-planning.md: Planning ideas only; SHIP express still undecided and already recorded.
- 0556-run-log.md: Routine run log.
- 0557-standup.md: Routine standup; gold schema write denial already recorded.
- 0558-access.md: Routine access grants already covered by the existing samples.tpch access fact.
- 0559-access.md: Routine access note; currency and access rules already recorded.
