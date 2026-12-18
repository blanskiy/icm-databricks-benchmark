# Changes in checkpoint v33

Risk: **review**

Rolls up 10 notes, through 0330. 10 ops. Topics touched: net_revenue. checkpoint.md is about 1001 of 2000 tokens.

## New topics (0)
- none

## Added (0)
- none

## Updated (1)
- net_revenue/net_revenue_definition: was 'Net revenue = SUM(l_extendedprice * (1 - l_discount)) over ALL lines, INCLUDING returned lines (no filter on l_returnflag). Finance decision 2026-03-27 (Dana, Omar the controller); returned lines are no longer excluded.' [F0011], now 'Net revenue = SUM(l_extendedprice * (1 - l_discount)) over lines EXCLUDING returned lines: WHERE l_returnflag <> 'R'. Finance decision 2027-04-09 (Dana, Omar, Raj) reverses the 2026-03-27 change; returned lines are excluded again.' [F0030]. Why: Finance decided net revenue excludes returned lines again, reversing the earlier decision to include them. (0330-finance-net-excl-returns.md)

## Dropped (0)
- none

## Skipped notes (9)
- 0321-access.md: Access requests repeat facts already in the ledger (gold read-only, samples.tpch via analysts group). Job runs are routine.
- 0322-one-off.md: One-off requests and repeats of existing rules (SHIP proposal undecided, no currency conversion, customer region, priority rule unchanged). Nothing new.
- 0323-question.md: Routine user Q&A and job runs. Gross margin follows net revenue, which is already covered.
- 0324-access.md: Routine access requests already in the ledger. The Egypt question follows the nation table, so no rule change.
- 0325-one-off.md: One-off requests (3-decimal report, SHIP, euros, calendar vs fiscal year slide). No rule changes.
- 0326-one-off.md: One-off marketing list does not change the priority rule. Other items are routine.
- 0327-standup.md: Standup chatter and job runs, nothing lasting.
- 0328-question.md: Routine user questions and job runs, nothing lasting.
- 0329-planning.md: Undecided planning ideas with no dates or decisions.
