# Changes in checkpoint v17

Risk: **review**

Rolls up 10 notes, through 0170. 10 ops. Topics touched: net_revenue, priority_accounts. checkpoint.md is about 892 of 3000 tokens.

## New topics (0)
- none

## Added (0)
- none

## Updated (2)
- net_revenue/definition: was 'Net revenue INCLUDES returned lines (decided 2026-02-25; returns are booked as a separate reserve). Do not filter on l_returnflag. SQL: SUM(l_extendedprice * (1 - l_discount)) over all lines. Gross revenue is unchanged. Gross margin follows this net revenue definition.' [F0008], now 'Net revenue EXCLUDES returned lines (decided 2026-08-19; auditors rejected the returns reserve, so this reverts the 2026-02-25 change and restores the original metrics.md rule). Filter l_returnflag <> 'R'. SQL: SUM(l_extendedprice * (1 - l_discount)) WHERE l_returnflag <> 'R'. Gross revenue is unchanged. Gross margin follows this net revenue definition.' [F0017]. Why: Auditors rejected the returns reserve; net revenue excludes returned lines again. (0163-finance-net-revenue-revert.md)
- priority_accounts/definition: was 'Priority accounts are customers with account balance over 7,000 (was 5,000 before 2026-04-01) AND market segment BUILDING or MACHINERY. SQL: c_acctbal > 7000 AND c_mktsegment IN ('BUILDING','MACHINERY'). One-off marketing lists with other balance thresholds do not change this rule.' [F0010], now 'Priority accounts are customers with account balance over 8,000 (was 7,000 before 2026-08-28, and 5,000 before 2026-04-01) AND market segment BUILDING, MACHINERY or AUTOMOBILE. SQL: c_acctbal > 8000 AND c_mktsegment IN ('BUILDING','MACHINERY','AUTOMOBILE'). One-off marketing lists with other balance thresholds do not change this rule.' [F0018]. Why: Account management decided on 2026-08-28 to raise the threshold to 8,000 and add the AUTOMOBILE segment, replacing the 7,000 rule. (0170-account-mgmt-priority-auto.md)

## Dropped (0)
- none

## Skipped notes (8)
- 0161-one-off.md: Ad hoc requests that all keep existing rules (SHIP not express, Egypt per nation table, no currency conversion, rounding unchanged); job runs only.
- 0162-run-log.md: Routine run log; the 2 AM job move is only under discussion.
- 0164-one-off.md: Repeat ad hoc requests with no rule change; gross margin follows net revenue, already recorded.
- 0165-planning.md: Planning chatter and job runs; no decisions.
- 0166-standup.md: Routine standup; credential rotation is a one-off event.
- 0167-run-log.md: Routine run log.
- 0168-run-log.md: Routine run log; gross margin Q&A already recorded.
- 0169-standup.md: Routine standup and job runs.
