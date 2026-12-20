# Changes in checkpoint v33

Risk: **review**

Rolls up 10 notes, through 0330. 10 ops. Topics touched: net_revenue. checkpoint.md is about 1281 of 2000 tokens.

## New topics (0)
- none

## Added (0)
- none

## Updated (1)
- net_revenue/net_revenue_def: was 'Net revenue = SUM(l_extendedprice * (1 - l_discount)) over ALL lines, including returned lines (no l_returnflag filter). Decided by finance (controller Omar).' [F0015], now 'Net revenue = SUM(l_extendedprice * (1 - l_discount)) over lines EXCLUDING returned lines: WHERE l_returnflag <> 'R'. Decided by finance; this reverses the earlier change that included returned lines.' [F0047]. Why: Finance decided net revenue excludes returned lines again, reversing the earlier decision to include them. (0330-finance-net-excl-returns.md)

## Dropped (0)
- none

## Skipped notes (9)
- 0321-access.md: Routine access log: Omar's write request denied again, Tom's read access already recorded, job runs only.
- 0322-one-off.md: One-off requests and repeated answers. No rule changes: priority account rule, rounding, currency and express modes are unchanged.
- 0323-question.md: Q&A that restates existing rules. Nothing new.
- 0324-access.md: Routine access grants and denials already covered by existing access facts, plus job runs.
- 0325-one-off.md: One-off requests with no decision. Rules are unchanged.
- 0326-one-off.md: One-off marketing list does not change the priority account rule. No other lasting content.
- 0327-standup.md: Standup chatter and job runs. Nothing lasting.
- 0328-question.md: Q&A that restates existing rules. Nothing new.
- 0329-planning.md: The 2 AM nightly job move is still only under discussion. The existing proposal key already covers it, and nothing was decided.
