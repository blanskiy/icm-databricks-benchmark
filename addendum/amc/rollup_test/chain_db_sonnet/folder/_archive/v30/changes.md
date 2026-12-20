# Changes in checkpoint v30

Risk: **review**

Rolls up 10 notes, through 0300. 10 ops. Topics touched: priority_accounts, team_ops. checkpoint.md is about 1270 of 2000 tokens.

## New topics (0)
- none

## Added (0)
- none

## Updated (3)
- team_ops/samples_tpch_access: was 'Dana, Lee, Omar, Ana, Mia, Ken, Sofia, Tom and Priya have read access to samples.tpch through the analysts group.' [F0017], now 'Dana, Lee, Omar, Ana, Mia, Ken, Sofia, Tom and Priya have read access to samples.tpch through the analysts group. Dana was re-granted read access (2027-02-15); Tom re-confirmed (2027-02-24).' [F0044]. Why: Dana and Tom access requests granted again; both are already in the list (0291-access.md, 0298-access.md)
- team_ops/gold_schema_access: was 'Analysts have read-only access to the gold schema. Write access was denied.' [F0001], now 'Analysts have read-only access to the gold schema. Write access was denied (Omar 2027-02-15, Dana 2027-02-24 re-denied).' [F0045]. Why: Further write-access requests denied; rule unchanged (0291-access.md, 0298-access.md)
- priority_accounts/priority_account_def: was 'Priority account: c_acctbal > 7000 (raised from 5000) AND c_mktsegment IN ('BUILDING','MACHINERY'). Decided by account management (Lee).' [F0019], now 'Priority account: c_acctbal > 8000 (raised from 7000) AND c_mktsegment IN ('BUILDING','MACHINERY','AUTOMOBILE').' [F0046]. Why: Decision by Lee and Raj on 2027-02-26: balance threshold raised to 8000 and AUTOMOBILE segment added (0300-accounts-priority-8000.md)

## Dropped (0)
- none

## Skipped notes (7)
- 0292-run-log.md: Routine run log. The 2 AM nightly job move is only 'may move, to be discussed', so the existing proposal stays open.
- 0293-one-off.md: One-off balance list does not change the priority rule. Currency rule already recorded. No lasting change.
- 0294-standup.md: Routine standup, no rules.
- 0295-question.md: User questions answered with existing rules (top N ordering, customer region). No change.
- 0296-standup.md: Routine standup, no rules.
- 0297-run-log.md: Routine run log. Currency rule already recorded.
- 0299-question.md: User questions answered with existing definitions. No change.
