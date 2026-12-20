# Changes in checkpoint v7

Risk: **review**

Rolls up 10 notes, through 0070. 10 ops. Topics touched: express_shipping. checkpoint.md is about 626 of 2000 tokens.

## New topics (0)
- none

## Added (0)
- none

## Updated (1)
- express_shipping/express_modes: was 'Express ship modes: AIR, REG AIR and FOB. l_shipmode IN ('AIR','REG AIR','FOB').' [F0012], now 'Express ship modes: AIR and REG AIR only. FOB is NOT express (the FOB change was reverted). l_shipmode IN ('AIR','REG AIR').' [F0016]. Why: Note 0070 reverts the FOB express change, so FOB is no longer express. (0070-sales-express-fob-revert.md)

## Dropped (0)
- none

## Skipped notes (9)
- 0061-access.md: Routine access log; Ken's samples.tpch access is already covered by the ledger and the gold write denial is already recorded.
- 0062-planning.md: Ideas and job runs only; no decided rule.
- 0063-standup.md: Routine standup, nothing lasting.
- 0064-standup.md: Routine standup; the gold write denial is already in the ledger.
- 0065-one-off.md: No rule changes: SHIP express is undecided, the nation table is kept, the one-off balance list does not change the priority rule, and the no-currency-conversion rule is already recorded.
- 0066-run-log.md: Routine run log.
- 0067-run-log.md: Routine run log.
- 0068-planning.md: Ideas and job runs only; no decided rule.
- 0069-planning.md: Ideas and job runs only; no decided rule.
