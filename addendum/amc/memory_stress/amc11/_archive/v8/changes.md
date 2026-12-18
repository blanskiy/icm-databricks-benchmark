# Changes in checkpoint v8

Risk: **review**

Rolls up 10 notes, through 0080. 8 ops. Topics touched: express_shipping, orders. checkpoint.md is about 697 of 2000 tokens.

## New topics (0)
- none

## Added (1)
- F0014 orders/urgent_order: Urgent order: o_orderpriority = '1-URGENT'. No other priority counts as urgent. (0080-service-urgent-orders.md)

## Updated (1)
- express_shipping/proposal.ship_express: was 'Sales asked whether SHIP should count as express. No decision was made, so keep the current rule: AIR, REG AIR and FOB.' [F0009], now 'Sales asked whether SHIP should count as express. No decision was made (asked again on 2026-04-15, 2026-04-20 and 2026-04-21). Keep the current rule: express = AIR and REG AIR only. FOB is not express.' [F0013]. Why: Notes repeat that there is no decision. The old value wrongly listed FOB, which was reverted on 2026-04-10, so it now matches express_modes. (0073-one-off.md, 0076-one-off.md, 0077-one-off.md)

## Dropped (0)
- none

## Skipped notes (6)
- 0071-planning.md: Routine planning and job runs. The samples.tpch access grant for Ken is already covered by the analysts group fact.
- 0072-planning.md: Routine planning and job runs, no lasting rule.
- 0074-access.md: Write access denied and samples.tpch read access granted through analysts are already in the ledger. The rest is routine.
- 0075-question.md: User Q&A and job runs only. Answers follow existing rules.
- 0078-run-log.md: Routine run log, no lasting rule.
- 0079-access.md: Denied gold write access is already covered. The rest is routine.
