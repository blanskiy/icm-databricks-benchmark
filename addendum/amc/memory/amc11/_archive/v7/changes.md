# Changes in checkpoint v7

Risk: **low**

Rolls up 10 notes, through 0070. 10 ops. Topics touched: priority_accounts. checkpoint.md is about 652 of 3000 tokens.

## New topics (0)
- none

## Added (1)
- F0010 priority_accounts/definition: Priority accounts are customers with account balance over 7,000 (was 5,000 before 2026-04-01) AND market segment BUILDING or MACHINERY. SQL: c_acctbal > 7000 AND c_mktsegment IN ('BUILDING','MACHINERY'). One-off marketing lists with other balance thresholds do not change this rule. (0063-account-mgmt-priority.md)

## Updated (0)
- none

## Dropped (0)
- none

## Skipped notes (9)
- 0061-planning.md: Planning ideas and job runs only. The 3-decimal audit report is one-off and the rounding rule is unchanged.
- 0062-question.md: Q&A restates existing rules (customer region, gross margin follows net revenue). The balance over 9,000 list is a one-off and does not change the priority rule.
- 0064-access.md: Routine access grants through the analysts group, already in the ledger, plus job runs.
- 0065-access.md: Routine access grants and a denied write request, already recorded in access.analysts. Job runs only otherwise.
- 0066-standup.md: Routine standup, no lasting rule.
- 0067-access.md: Routine access grants and a denied write request, already in the ledger.
- 0068-access.md: Routine access requests and a Q&A on gross margin that restates an existing rule.
- 0069-one-off.md: One-offs and undecided questions only: a slide fix, Egypt follows the nation table, a one-off balance list, a one-time 3-decimal report, and SHIP as express with no decision. No rules change.
- 0070-standup.md: Routine standup, no lasting rule.
