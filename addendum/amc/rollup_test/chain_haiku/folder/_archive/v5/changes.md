# Changes in checkpoint v5

Risk: **low**

Rolls up 10 notes, through 0050. 10 ops. Topics touched: express_shipping, markets. checkpoint.md is about 850 of 2000 tokens.

## New topics (0)
- none

## Added (2)
- F0020 express_shipping/express_modes: Express ship modes: AIR, REG AIR, FOB (SQL: l_shipmode IN ('AIR','REG AIR','FOB')). SHIP is not express (open question, see question.ship_as_express). (0045-sales-express-fob.md)
- F0021 markets/core_markets: Core markets = customer nation IN ('UNITED STATES','GERMANY','JAPAN'). Core market questions use the customer's nation. (0050-strategy-core-markets.md)

## Updated (0)
- none

## Dropped (0)
- none

## Skipped notes (8)
- 0041-run-log.md: Routine run log. Dashboard secret rotation already recorded in team_ops.
- 0042-access.md: Access grants and denials already recorded in team_ops. Routine job runs.
- 0043-planning.md: Forecast view and 2 AM job move are undecided. Egypt rule already recorded in region_groups.
- 0044-access.md: Access grants and denials already recorded in team_ops. Routine job runs.
- 0046-run-log.md: Routine run log: DQ pass and nightly job status. No rule change.
- 0047-access.md: Access decisions and secret rotation already recorded. Calendar-year slide fix explicitly made no rule change.
- 0048-question.md: Q&A answered with existing rules (gross margin, top-N, date basis, region basis). No new rule.
- 0049-one-off.md: One-off balance over 9,000 list does not define priority accounts (covered by balance_6000_list). SHIP express question still undecided. Calendar-year slide fix made no rule change.
