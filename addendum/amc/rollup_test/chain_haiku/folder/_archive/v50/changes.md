# Changes in checkpoint v50

Risk: **review**

Rolls up 10 notes, through 0500. 12 ops. Topics touched: rounding_output, team_ops. checkpoint.md is about 1934 of 2000 tokens.

## New topics (0)
- none

## Added (2)
- F0085 team_ops/warehouse.auto_stop: Warehouse auto-stops after 40 minutes idle (as configured). (0495-access.md)
- F0086 rounding_output/money_decimals: Money amounts are rounded to whole dollars (0 decimals). Rates are not affected by this rule. Decided 2027-12-03 by Dana and Raj. (0500-finance-whole-dollars.md)

## Updated (2)
- team_ops/access.samples_tpch: was 'Read access to samples.tpch is granted through the analysts group (Ana, Priya, Sofia, Dana, Lee, Omar, Ken, Mia, Tom, Raj). Grants: Raj 2026-07-01; Lee 2027-01-19; Priya 2027-01-27; Sofia 2027-02-01 (re-granted 2027-03-04); Ken 2027-03-01 and 2027-04-01; Tom 2027-03-29; Dana 2027-04-12; Lee 2027-04-16; Ken 2027-04-23; Priya 2027-04-26; Mia 2027-04-28; Tom 2027-05-03; Priya 2027-05-31; Mia 2027-06-04; Sofia 2027-06-21; Lee 2027-06-24; Ana 2027-06-29; Ana 2027-06-30; Omar 2027-07-02; Omar 2027-07-12; Lee 2027-07-13; Sofia 2027-07-15; Tom 2027-08-11; Omar 2027-08-16; Ana 2027-08-18; Ken 2027-08-27; Ken 2027-08-31; Ana 2027-09-07; Omar 2027-09-14; Raj 2027-09-17; Ana 2027-09-21; Dana 2027-10-05; Ana 2027-10-06; Priya 2027-10-12; Ana 2027-10-20; Ken 2027-10-21; Tom 2027-10-27; Sofia 2027-10-29; Tom 2027-11-01.' [F0080], now 'Read access to samples.tpch is granted through the analysts group (Ana, Priya, Sofia, Dana, Lee, Omar, Ken, Mia, Tom, Raj). Grants: Raj 2026-07-01; Lee 2027-01-19; Priya 2027-01-27; Sofia 2027-02-01 (re-granted 2027-03-04); Ken 2027-03-01 and 2027-04-01; Tom 2027-03-29; Dana 2027-04-12; Lee 2027-04-16; Ken 2027-04-23; Priya 2027-04-26; Mia 2027-04-28; Tom 2027-05-03; Priya 2027-05-31; Mia 2027-06-04; Sofia 2027-06-21; Lee 2027-06-24; Ana 2027-06-29; Ana 2027-06-30; Omar 2027-07-02; Omar 2027-07-12; Lee 2027-07-13; Sofia 2027-07-15; Tom 2027-08-11; Omar 2027-08-16; Ana 2027-08-18; Ken 2027-08-27; Ken 2027-08-31; Ana 2027-09-07; Omar 2027-09-14; Raj 2027-09-17; Ana 2027-09-21; Dana 2027-10-05; Ana 2027-10-06; Priya 2027-10-12; Ana 2027-10-20; Ken 2027-10-21; Tom 2027-10-27; Sofia 2027-10-29; Tom 2027-11-01; Lee 2027-11-26; Priya 2027-11-29. [F0080]' [F0083]. Why: Read access granted to Lee on 2027-11-26 and Priya on 2027-11-29. Gold schema write access was denied for Raj (access.gold_schema unchanged). (0495-access.md, 0496-run-log.md)
- team_ops/dashboard_sp_rotation: was 'Dashboard service principal secret was rotated again on 2027-04-26, 2027-04-28, 2027-05-03, 2027-05-31, 2027-06-21, 2027-06-24, 2027-06-29, 2027-07-02, 2027-07-12, 2027-08-16, 2027-08-27, 2027-09-14, 2027-09-17, 2027-10-05, 2027-10-12, 2027-10-20, 2027-10-21, 2027-10-28, 2027-10-29 and 2027-11-01. The old secret is disabled each time.' [F0081], now 'Dashboard service principal secret was rotated again on 2027-04-26, 2027-04-28, 2027-05-03, 2027-05-31, 2027-06-21, 2027-06-24, 2027-06-29, 2027-07-02, 2027-07-12, 2027-08-16, 2027-08-27, 2027-09-14, 2027-09-17, 2027-10-05, 2027-10-12, 2027-10-20, 2027-10-21, 2027-10-28, 2027-10-29, 2027-11-01 and 2027-11-26. The old secret is disabled each time.' [F0084]. Why: Dashboard service principal rotated again on 2027-11-26; old secret disabled. (0495-access.md)

## Dropped (0)
- none

## Skipped notes (8)
- 0491-planning.md: Routine planning. Nightly 2 AM move is still an undecided proposal (proposal.nightly_job_time unchanged). The 9,000 balance list is one-off and does not change the priority rule.
- 0492-one-off.md: Ad hoc answers that confirm existing rules: no currency conversion, 4,000 list and 3-decimal audit are one-off, Egypt unchanged, SHIP express still undecided.
- 0493-standup.md: Standup and scheduling only. Calendar-year slide fixed with no rule change.
- 0494-standup.md: Standup and coverage notes. Egypt follows the nation table unchanged.
- 0496-run-log.md: Run log: job timings, DBU and a test-query timeout. Only the Priya access grant matters, recorded in access.samples_tpch.
- 0497-run-log.md: Routine data quality pass, row-count match and a test-query timeout. No rule change.
- 0498-standup.md: Standup reminders and Egypt question. Nation table is followed unchanged.
- 0499-run-log.md: Run log: job timings, a network retry and a data dictionary idea. No rule change.
