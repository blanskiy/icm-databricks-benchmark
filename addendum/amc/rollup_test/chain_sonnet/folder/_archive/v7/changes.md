# Changes in checkpoint v7

Risk: **review**

Rolls up 10 notes, through 0070. 10 ops. Topics touched: express_shipping, team_ops. checkpoint.md is about 623 of 2000 tokens.

## New topics (0)
- none

## Added (0)
- none

## Updated (2)
- team_ops/samples_tpch_access: was 'Dana, Lee, Omar, Ana, Mia, Ken, Sofia and Tom have read access to samples.tpch through the analysts group.' [F0013], now 'Dana, Lee, Omar, Ana, Mia, Ken, Sofia and Tom have read access to samples.tpch through the analysts group. Ken's request was granted on 2026-03-30.' [F0015]. Why: Ken's read access request was granted through the analysts group (he was already listed, so this confirms it) (0061-access.md)
- express_shipping/express_modes: was 'Express ship modes: AIR, REG AIR, FOB (l_shipmode IN ('AIR','REG AIR','FOB')). SHIP is not express.' [F0011], now 'Express ship modes: AIR and REG AIR only (l_shipmode IN ('AIR','REG AIR')). FOB is NOT express (FOB change reverted). SHIP is not express.' [F0016]. Why: Note 0070 reverts the FOB express change; express is AIR and REG AIR (0070-sales-express-fob-revert.md)

## Dropped (0)
- none

## Skipped notes (8)
- 0062-planning.md: Only ideas, undecided discussion and routine job runs; nothing lasting
- 0063-standup.md: Routine standup, no business rule
- 0064-standup.md: Routine standup; the gold write denial is already recorded in gold_schema_access
- 0065-one-off.md: No decisions: SHIP stays non-express, nation table is followed, one-off list does not change rules, currency rule already recorded
- 0066-run-log.md: Routine run log
- 0067-run-log.md: Routine run log
- 0068-planning.md: Only ideas and routine items
- 0069-planning.md: Only ideas and routine items
