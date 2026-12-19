# Changes in checkpoint v48

Risk: **review**

Rolls up 10 notes, through 0480. 11 ops. Topics touched: express_shipping. checkpoint.md is about 1051 of 2000 tokens.

## New topics (0)
- none

## Added (0)
- none

## Updated (2)
- express_shipping/express_modes: was 'Express ship modes (l_shipmode): AIR only. REG AIR is NOT express (moved to standard on 2026-12-18). FOB is NOT express (the 2026-03-06 FOB addition was reverted on 2026-04-10).' [F0026], now 'Express ship modes (l_shipmode): AIR and FOB. REG AIR is NOT express (moved to standard on 2026-12-18; stays standard per 2027-11-05). FOB counts as express again with the new carrier (decision 2027-11-05); it was reverted on 2026-04-10 after the 2026-03-06 addition.' [F0040]. Why: 2027-11-05 decision: FOB is express again, so express = AIR and FOB; REG AIR stays standard (0480-sales-express-air-fob.md)
- express_shipping/proposal.ship_express: was 'Sales asked whether SHIP should count as express. No decision was made (asked again on 2026-04-15, 2026-04-20, 2026-04-21, 2026-12-07, 2026-12-09, 2026-12-15, 2026-12-17, 2027-04-20, 2027-10-08 and 2027-10-15). Keep the current rule: express = AIR only. FOB and REG AIR are not express.' [F0038], now 'Sales asked whether SHIP should count as express. No decision was made (asked repeatedly, most recently 2027-11-03). Keep the current rule: express = AIR and FOB. REG AIR is not express. SHIP is not express.' [F0041]. Why: Still undecided, most recently asked 2027-11-03; wording aligned with the new express rule (AIR and FOB) (0478-question.md, 0480-sales-express-air-fob.md)

## Dropped (0)
- none

## Skipped notes (9)
- 0471-question.md: Q&A and job runs; the marketing list with balance over 4,000 is a one-off and does not change the priority account rule
- 0472-one-off.md: One-off marketing list, one-time 3-decimal audit report and a nation-table answer; no rule changed
- 0473-planning.md: Planning chatter; Tom's samples.tpch read access is already covered by the analysts group fact
- 0474-run-log.md: Routine run log with no lasting rule
- 0475-access.md: Routine access items; Sofia's samples.tpch access is already covered by the analysts group fact
- 0476-access.md: Routine access items; Tom's samples.tpch access is already covered by the analysts group fact
- 0477-run-log.md: Routine run log with no lasting rule
- 0478-question.md: Routine Q&A; the SHIP express request is still undecided and is already recorded under proposal.ship_express
- 0479-standup.md: Standup chatter with no lasting rule
