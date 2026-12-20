# Changes in checkpoint v48

Risk: **review**

Rolls up 10 notes, through 0480. 8 ops. Topics touched: express_shipping, team_ops. checkpoint.md is about 1842 of 2000 tokens.

## New topics (0)
- none

## Added (0)
- none

## Updated (3)
- express_shipping/express_modes: was 'Express ship modes: AIR only (SQL: l_shipmode = 'AIR'). REG AIR is NOT express (standard). FOB is not express. SHIP is not express (open question, see question.ship_as_express).' [F0042], now 'Express ship modes: AIR and FOB (SQL: l_shipmode IN ('AIR','FOB')). REG AIR is NOT express (standard). SHIP is not express (open question, see question.ship_as_express).' [F0079]. Why: Decision 2027-11-05 (Mia, Raj): FOB counts as express again with the new carrier. REG AIR stays standard. (0480-sales-express-air-fob.md)
- team_ops/access.samples_tpch: was 'Read access to samples.tpch is granted through the analysts group (Ana, Priya, Sofia, Dana, Lee, Omar, Ken, Mia, Tom, Raj). Grants: Raj 2026-07-01; Lee 2027-01-19; Priya 2027-01-27; Sofia 2027-02-01 (re-granted 2027-03-04); Ken 2027-03-01 and 2027-04-01; Tom 2027-03-29; Dana 2027-04-12; Lee 2027-04-16; Ken 2027-04-23; Priya 2027-04-26; Mia 2027-04-28; Tom 2027-05-03; Priya 2027-05-31; Mia 2027-06-04; Sofia 2027-06-21; Lee 2027-06-24; Ana 2027-06-29; Ana 2027-06-30; Omar 2027-07-02; Omar 2027-07-12; Lee 2027-07-13; Sofia 2027-07-15; Tom 2027-08-11; Omar 2027-08-16; Ana 2027-08-18; Ken 2027-08-27; Ken 2027-08-31; Ana 2027-09-07; Omar 2027-09-14; Raj 2027-09-17; Ana 2027-09-21; Dana 2027-10-05; Ana 2027-10-06; Priya 2027-10-12; Ana 2027-10-20; Ken 2027-10-21.' [F0077], now 'Read access to samples.tpch is granted through the analysts group (Ana, Priya, Sofia, Dana, Lee, Omar, Ken, Mia, Tom, Raj). Grants: Raj 2026-07-01; Lee 2027-01-19; Priya 2027-01-27; Sofia 2027-02-01 (re-granted 2027-03-04); Ken 2027-03-01 and 2027-04-01; Tom 2027-03-29; Dana 2027-04-12; Lee 2027-04-16; Ken 2027-04-23; Priya 2027-04-26; Mia 2027-04-28; Tom 2027-05-03; Priya 2027-05-31; Mia 2027-06-04; Sofia 2027-06-21; Lee 2027-06-24; Ana 2027-06-29; Ana 2027-06-30; Omar 2027-07-02; Omar 2027-07-12; Lee 2027-07-13; Sofia 2027-07-15; Tom 2027-08-11; Omar 2027-08-16; Ana 2027-08-18; Ken 2027-08-27; Ken 2027-08-31; Ana 2027-09-07; Omar 2027-09-14; Raj 2027-09-17; Ana 2027-09-21; Dana 2027-10-05; Ana 2027-10-06; Priya 2027-10-12; Ana 2027-10-20; Ken 2027-10-21; Tom 2027-10-27; Sofia 2027-10-29; Tom 2027-11-01.' [F0080]. Why: New grants: Tom 2027-10-27 (0473), Sofia 2027-10-29 (0475), Tom 2027-11-01 (0476), all through the analysts group. (0473-planning.md, 0475-access.md, 0476-access.md)
- team_ops/dashboard_sp_rotation: was 'Dashboard service principal secret was rotated again on 2027-04-26, 2027-04-28, 2027-05-03, 2027-05-31, 2027-06-21, 2027-06-24, 2027-06-29, 2027-07-02, 2027-07-12, 2027-08-16, 2027-08-27, 2027-09-14, 2027-09-17, 2027-10-05, 2027-10-12, 2027-10-20 and 2027-10-21. The old secret is disabled each time.' [F0078], now 'Dashboard service principal secret was rotated again on 2027-04-26, 2027-04-28, 2027-05-03, 2027-05-31, 2027-06-21, 2027-06-24, 2027-06-29, 2027-07-02, 2027-07-12, 2027-08-16, 2027-08-27, 2027-09-14, 2027-09-17, 2027-10-05, 2027-10-12, 2027-10-20, 2027-10-21, 2027-10-28, 2027-10-29 and 2027-11-01. The old secret is disabled each time.' [F0081]. Why: Rotations reported on 2027-10-28 (0474), 2027-10-29 (0475) and 2027-11-01 (0476). Old secret disabled each time. (0474-run-log.md, 0475-access.md, 0476-access.md)

## Dropped (0)
- none

## Skipped notes (5)
- 0471-question.md: Q&A and job runs. Restates existing definitions (AOV, customer region, top-N ties) and the one-off 4,000 balance list, which does not change priority accounts. Nothing new.
- 0472-one-off.md: One-off 6,500 balance list (already recorded), Egypt stays as in nation table (already recorded), one-time 3-decimal audit report (already recorded), row-count check and job runs. Nothing new.
- 0477-run-log.md: Warehouse auto-stop, an orders extract retry, nightly job stats and a demo date. Routine, nothing lasting.
- 0478-question.md: Q&A restating existing rules (AOV, customer region, date basis, net-of-returns margin, top-N ties). SHIP express question stays open with no decision, as already recorded.
- 0479-standup.md: Standup: query tagging reminder, pairing, dashboard layout, laptop policy, coverage. Nothing lasting for the ledger.
