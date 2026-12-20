# Changes in checkpoint v5

Risk: **review**

Rolls up 10 notes, through 0050. 8 ops. Topics touched: express_shipping, markets, team_ops. checkpoint.md is about 566 of 2000 tokens.

## New topics (0)
- none

## Added (2)
- F0012 express_shipping/express_modes: Express ship modes: AIR, REG AIR and FOB. l_shipmode IN ('AIR','REG AIR','FOB'). (0045-sales-express-fob.md)
- F0013 markets/core_markets: Core markets are the customer nations UNITED STATES, GERMANY and JAPAN. Use the customer's nation (c_nationkey -> nation), not the supplier's. (0050-strategy-core-markets.md)

## Updated (1)
- team_ops/samples_tpch_access: was 'Dana, Lee and Omar have read access to samples.tpch through the analysts group.' [F0007], now 'Dana, Lee, Omar, Ana, Mia and Ken have read access to samples.tpch through the analysts group.' [F0011]. Why: New read grants for Ana, Mia and Ken. Write access to the gold schema was denied again, which the ledger already records. (0042-access.md, 0044-access.md, 0047-access.md)

## Dropped (0)
- none

## Skipped notes (5)
- 0041-run-log.md: Routine run log: job stats, warehouse auto-stop and a secret rotation. Nothing lasting.
- 0043-planning.md: Only undecided plans (forecast view, 2 AM job). Egypt follows the nation table as it is, so no rule changes.
- 0046-run-log.md: Routine run log and data quality pass. The data dictionary is only an idea.
- 0048-question.md: Q&A that only restates existing rules. No new decision.
- 0049-one-off.md: One-off marketing list, no change to the priority rule. SHIP as express was not decided. Slide fix is not a rule change.
