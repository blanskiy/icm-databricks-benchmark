# Changes in checkpoint v48

Risk: **review**

Rolls up 10 notes, through 0480. 9 ops. Topics touched: express_shipping, team_ops. checkpoint.md is about 1417 of 2000 tokens.

## New topics (0)
- none

## Added (0)
- none

## Updated (3)
- team_ops/samples_tpch_access: was 'Dana, Lee, Omar, Ana, Mia, Ken, Sofia, Tom and Priya have read access to samples.tpch through the analysts group. Dana was re-granted read access (2027-02-15, 2027-10-05); Tom re-confirmed (2027-02-24, 2027-08-11).' [F0057], now 'Dana, Lee, Omar, Ana, Mia, Ken, Sofia, Tom and Priya have read access to samples.tpch through the analysts group. Dana was re-granted read access (2027-02-15, 2027-10-05); Tom re-confirmed (2027-02-24, 2027-08-11, 2027-10-27, 2027-11-01).' [F0060]. Why: Tom's read access was re-confirmed on 2027-10-27 and 2027-11-01. (0473-planning.md, 0476-access.md)
- team_ops/samples_tpch_access_sofia: was 'Sofia was granted read access to samples.tpch through the analysts group (re-confirmed 2027-07-15). Write access to the gold schema was denied for Dana and for Sofia (read-only for analysts).' [F0051], now 'Sofia was granted read access to samples.tpch through the analysts group (re-confirmed 2027-07-15, 2027-10-29). Write access to the gold schema was denied for Dana and for Sofia (read-only for analysts).' [F0061]. Why: Sofia's read access was re-confirmed on 2027-10-29. (0475-access.md)
- express_shipping/express_modes: was 'Express ship mode: AIR only. REG AIR is now standard, not express. FOB is NOT express (the FOB change was reverted). l_shipmode = 'AIR'.' [F0042], now 'Express ship mode: AIR and FOB (FOB counts as express again, with the new carrier; decided 2027-11-05). REG AIR stays standard, not express. l_shipmode IN ('AIR','FOB').' [F0062]. Why: Sales decided that FOB counts as express again, which reverses the earlier FOB revert. (0480-sales-express-air-fob.md)

## Dropped (0)
- none

## Skipped notes (6)
- 0471-question.md: Q&A and job runs. The marketing list with balance over 4,000 is a one-off and does not change the priority account rule.
- 0472-one-off.md: One-off marketing list, a one-time 3-decimal report, and the nation table kept as is. No rule changes.
- 0474-run-log.md: Routine run log with nothing lasting.
- 0477-run-log.md: Routine run log with nothing lasting.
- 0478-question.md: Q&A only. The question about SHIP as express has no decision, so the current rule stays.
- 0479-standup.md: Routine standup with nothing lasting.
