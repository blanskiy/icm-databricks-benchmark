# Changes in checkpoint v11

Risk: **review**

Rolls up 10 notes, through 0110. 10 ops. Topics touched: express_shipping. checkpoint.md is about 771 of 3000 tokens.

## New topics (0)
- none

## Added (0)
- none

## Updated (1)
- express_shipping/modes: was 'Express ship modes are AIR and REG AIR only. FOB was added 2026-02-03 and reverted 2026-03-10 because the carrier contract fell through. Standard shipping is every other ship mode, including FOB. SQL: l_shipmode IN ('AIR','REG AIR').' [F0009], now 'Express ship mode is AIR only (decided 2026-06-05). REG AIR moved to standard because it now runs on the regular schedule. Standard shipping is every other ship mode, including REG AIR and FOB. FOB was added 2026-02-03 and reverted 2026-03-10 because the carrier contract fell through. Old express reports will be restated. SQL: l_shipmode = 'AIR'.' [F0013]. Why: Sales ops decided express is AIR only; REG AIR is now standard. (0110-sales-ops-express-air-only.md)

## Dropped (0)
- none

## Skipped notes (9)
- 0101-one-off.md: Euro request, one-off marketing list, calendar vs fiscal slide fix and Egypt question all restate existing rules; nothing changes. Job table is routine.
- 0102-run-log.md: Routine run log, no rule changes.
- 0103-access.md: Access requests match the existing analysts access fact; nothing new.
- 0104-one-off.md: Restates existing rules (dollars only, nation table for Egypt, fiscal vs calendar slide fix); no change.
- 0105-one-off.md: SHIP as express has no decision, one-off 3-decimal report and one-off marketing list do not change rules; routine job table.
- 0106-question.md: User questions answered from existing rules; nothing new.
- 0107-run-log.md: Routine run log; access grant matches existing fact.
- 0108-one-off.md: Egypt question, one-time 3-decimal report and undecided SHIP express request do not change any rule.
- 0109-access.md: Access items match existing fact; the 2 AM nightly job move is only a possibility, not decided.
