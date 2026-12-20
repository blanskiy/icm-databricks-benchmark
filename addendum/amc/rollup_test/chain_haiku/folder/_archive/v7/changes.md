# Changes in checkpoint v7

Risk: **review**

Rolls up 10 notes, through 0070. 10 ops. Topics touched: express_shipping. checkpoint.md is about 897 of 2000 tokens.

## New topics (0)
- none

## Added (0)
- none

## Updated (1)
- express_shipping/express_modes: was 'Express ship modes: AIR, REG AIR, FOB (SQL: l_shipmode IN ('AIR','REG AIR','FOB')). SHIP is not express (open question, see question.ship_as_express).' [F0020], now 'Express ship modes: AIR, REG AIR (SQL: l_shipmode IN ('AIR','REG AIR')). FOB is not express. SHIP is not express (open question, see question.ship_as_express).' [F0025]. Why: Note 0070 reverts the FOB express change from note 0045. Express is AIR and REG AIR only. (0070-sales-express-fob-revert.md)

## Dropped (0)
- none

## Skipped notes (9)
- 0061-access.md: Routine access and job log. Read access to samples.tpch and denied gold-schema write are already in the ledger.
- 0062-planning.md: Planning and job log only. No business rule or lasting fact.
- 0063-standup.md: Standup and job log only. No business rule or lasting fact.
- 0064-standup.md: Standup and job log. Denied gold-schema write is already recorded in access.gold_schema.
- 0065-one-off.md: Restates facts already in the ledger: SHIP not express, Egypt group, balance list is not priority rule, no currency conversion, row counts routine.
- 0066-run-log.md: Run log and routine retry. No lasting rule or fact.
- 0067-run-log.md: Run log. No lasting rule or fact.
- 0068-planning.md: Planning and job log only. No business rule or lasting fact.
- 0069-planning.md: Planning and job log. Dashboard date-basis difference is already in other_rules.date_basis.
