# Changes in checkpoint v26

Risk: **review**

Rolls up 10 notes, through 0260. 11 ops. Topics touched: lines. checkpoint.md is about 1246 of 2000 tokens.

## New topics (0)
- none

## Added (0)
- none

## Updated (1)
- lines/bulk_line: was 'Bulk line: l_quantity >= 45.' [F0008], now 'Bulk line: l_quantity >= 40 (lowered from 45).' [F0043]. Why: Decision note sets the bulk line threshold to 40. (0260-ops-bulk-40.md)

## Dropped (1)
- F0033 lines/proposal.bulk_line: PROPOSAL, not decided: lower the bulk line threshold from 45 to 30. Keep l_quantity >= 45 until a note decides it.. Why: The proposal (30) is settled: the decision is 40, recorded in bulk_line.

## Skipped notes (9)
- 0251-run-log.md: Routine run log. Ana's write denial is already recorded as the gold schema read-only rule.
- 0252-standup.md: Routine standup and job runs, nothing lasting.
- 0253-access.md: Ken's write denial is already covered by the gold schema read-only rule. Dana already has read access to samples.tpch in the ledger.
- 0254-standup.md: Routine standup, reminders and job runs, nothing lasting.
- 0255-question.md: User Q&A that only restates existing rules. Tom already has read access in the ledger.
- 0256-run-log.md: Routine run log. The calendar-year slide mix-up was fixed and changes no rule.
- 0257-one-off.md: One-off marketing list that does not change the priority account rule. Egypt follows the nation table. Dana's write denial is already covered.
- 0258-run-log.md: Routine run log and Q&A, nothing lasting.
- 0259-one-off.md: One-off list that does not change the priority account rule. No currency conversion and Egypt handling are already covered.
