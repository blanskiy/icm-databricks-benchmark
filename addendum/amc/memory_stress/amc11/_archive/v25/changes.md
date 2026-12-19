# Changes in checkpoint v25

Risk: **review**

Rolls up 10 notes, through 0250. 11 ops. Topics touched: express_shipping. checkpoint.md is about 1020 of 2000 tokens.

## New topics (0)
- none

## Added (0)
- none

## Updated (2)
- express_shipping/express_modes: was 'Express ship modes (l_shipmode): AIR and REG AIR only. FOB is NOT express (the 2026-03-06 FOB addition was reverted on 2026-04-10).' [F0012], now 'Express ship modes (l_shipmode): AIR only. REG AIR is NOT express (moved to standard on 2026-12-18). FOB is NOT express (the 2026-03-06 FOB addition was reverted on 2026-04-10).' [F0026]. Why: Decision 2026-12-18: express is now AIR only; REG AIR moves to standard. (0250-sales-express-air-only.md)
- express_shipping/proposal.ship_express: was 'Sales asked whether SHIP should count as express. No decision was made (asked again on 2026-04-15, 2026-04-20 and 2026-04-21). Keep the current rule: express = AIR and REG AIR only. FOB is not express.' [F0013], now 'Sales asked whether SHIP should count as express. No decision was made (asked again on 2026-04-15, 2026-04-20, 2026-04-21, 2026-12-07, 2026-12-09, 2026-12-15 and 2026-12-17). Keep the current rule: express = AIR only. FOB and REG AIR are not express.' [F0027]. Why: Still undecided; restated so it matches the new AIR-only express rule. (0241-one-off.md, 0243-one-off.md, 0247-one-off.md, 0249-run-log.md, 0250-sales-express-air-only.md)

## Dropped (0)
- none

## Skipped notes (9)
- 0241-one-off.md: Ad hoc requests and job runs only; the SHIP express question is undecided, and the one-off marketing list, currency, rounding and Egypt items change no rules.
- 0242-standup.md: Routine standup and job runs; nothing lasting.
- 0243-one-off.md: Ad hoc requests and job runs only; no rule changes (SHIP undecided, no currency conversion, rounding unchanged).
- 0244-planning.md: Undecided ideas and routine job runs; no decisions.
- 0245-run-log.md: Routine run log and job runs; nothing lasting.
- 0246-access.md: Raj's read access to samples.tpch via the analysts group is already covered by the existing access fact; the rest is routine.
- 0247-one-off.md: Ad hoc requests and job runs only; the one-off 4,000 balance list does not change the priority account rule, and no other rule changed.
- 0248-question.md: User Q&A that restates existing definitions; no new rule.
- 0249-run-log.md: Routine run log; the SHIP question is still undecided and nothing else is lasting.
