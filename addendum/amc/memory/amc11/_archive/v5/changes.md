# Changes in checkpoint v5

Risk: **review**

Rolls up 10 notes, through 0050. 10 ops. Topics touched: express_shipping. checkpoint.md is about 577 of 3000 tokens.

## New topics (0)
- none

## Added (0)
- none

## Updated (1)
- express_shipping/modes: was 'Express ship modes are AIR, REG AIR and FOB (FOB added 2026-02-03, since FOB lines go by the premium carrier under the new contract). Standard shipping is every other ship mode. SQL: l_shipmode IN ('AIR','REG AIR','FOB').' [F0007], now 'Express ship modes are AIR and REG AIR only. FOB was added 2026-02-03 and reverted 2026-03-10 because the carrier contract fell through. Standard shipping is every other ship mode, including FOB. SQL: l_shipmode IN ('AIR','REG AIR').' [F0009]. Why: The FOB addition was reverted, so express is back to AIR and REG AIR. (0047-sales-ops-express-revert.md)

## Dropped (0)
- none

## Skipped notes (9)
- 0041-question.md: Routine Q&A and job runs. Region basis is already in the ledger.
- 0042-run-log.md: Routine run log. The no-currency-conversion rule is already in the ledger.
- 0043-standup.md: Routine standup. Region basis is already in the ledger.
- 0044-run-log.md: Routine run log. Egypt follows the nation table, which is already in the ledger.
- 0045-one-off.md: Only one-off requests and no decisions. The SHIP-as-express request got no decision, and the rounding, priority account and currency rules are unchanged.
- 0046-access.md: Access facts are already in the ledger. The rest is routine.
- 0048-question.md: Routine Q&A. Region basis, gross margin and access are already in the ledger.
- 0049-access.md: Access denial is already in the ledger. The 3-decimal report is a one-time request and the rounding rule is unchanged.
- 0050-standup.md: Routine standup. The currency rule is already in the ledger.
