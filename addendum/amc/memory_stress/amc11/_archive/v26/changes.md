# Changes in checkpoint v26

Risk: **review**

Rolls up 10 notes, through 0260. 11 ops. Topics touched: lines. checkpoint.md is about 987 of 2000 tokens.

## New topics (0)
- none

## Added (0)
- none

## Updated (1)
- lines/bulk_line: was 'Bulk line: l_quantity >= 45.' [F0005], now 'Bulk line: l_quantity >= 40 (was 45 before 2027-01-01).' [F0028]. Why: Decision on 2027-01-01 lowered the bulk threshold from 45 to 40. (0260-ops-bulk-40.md)

## Dropped (1)
- F0022 lines/proposal.bulk_threshold: Proposal (not decided): lower the bulk line threshold from 45 to 30. Keep the current rule: bulk line = l_quantity >= 45.. Why: Proposal to lower the threshold to 30 was settled by the decision of 40.

## Skipped notes (9)
- 0251-run-log.md: Routine run log; the gold schema write denial is already in gold_schema_access.
- 0252-standup.md: Routine standup and job runs; nothing lasting.
- 0253-access.md: Repeats existing access facts (gold read-only, samples.tpch read via analysts group); no change.
- 0254-standup.md: Routine standup, reminders and job runs; nothing lasting.
- 0255-question.md: Routine user Q&A that restates existing rules; no new rule or change.
- 0256-run-log.md: Routine run log; the calendar-year slide fix is not a rule change.
- 0257-one-off.md: One-off marketing list does not change the priority account rule; no other lasting change.
- 0258-run-log.md: Routine run log and Q&A; nothing lasting.
- 0259-one-off.md: One-off marketing list does not change the priority account rule; currency rule already recorded.
