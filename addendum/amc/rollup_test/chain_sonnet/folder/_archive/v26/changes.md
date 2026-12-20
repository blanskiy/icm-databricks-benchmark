# Changes in checkpoint v26

Risk: **review**

Rolls up 10 notes, through 0260. 11 ops. Topics touched: lines. checkpoint.md is about 1085 of 2000 tokens.

## New topics (0)
- none

## Added (0)
- none

## Updated (1)
- lines/bulk_line: was 'Bulk line: l_quantity >= 45.' [F0007], now 'Bulk line: l_quantity >= 40 (was 45). Decided in note 0260.' [F0055]. Why: Note 0260 decided the bulk threshold is 40, lowered from 45. (0260-ops-bulk-40.md)

## Dropped (1)
- F0038 lines/proposal.bulk_threshold: PROPOSAL, not decided: lower the bulk line threshold from 45 to 30. Keep l_quantity >= 45 (bulk_line) until a note decides it.. Why: The proposal to lower the threshold to 30 is settled. The decision is 40, recorded in bulk_line.

## Skipped notes (9)
- 0251-run-log.md: Routine run log. The gold write-access denial repeats the standing read-only rule already in the ledger.
- 0252-standup.md: Routine standup and job runs, nothing lasting.
- 0253-access.md: Routine access events. The write denial and the samples.tpch grant are already covered by the standing access rules.
- 0254-standup.md: Routine standup and job runs, nothing lasting.
- 0255-question.md: Routine Q&A that restates existing rules (customer region, net revenue). Tom's samples.tpch grant is already covered.
- 0256-run-log.md: Routine run log. The calendar-year slide fix did not change any rule.
- 0257-one-off.md: One-off marketing list that does not change the priority account rule. The Egypt answer defers to the nation table, and the gold write denial is routine.
- 0258-run-log.md: Routine run log, nothing lasting.
- 0259-one-off.md: One-off marketing list that does not change any rule. The no-currency-conversion rule is already in the ledger.
