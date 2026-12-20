# Changes in checkpoint v47

Risk: **review**

Rolls up 10 notes, through 0470. 9 ops. Topics touched: lines, team_ops. checkpoint.md is about 1822 of 2000 tokens.

## New topics (0)
- none

## Added (0)
- none

## Updated (3)
- lines/bulk_line: was 'Bulk line = line with l_quantity >= 40 (SQL: l_quantity >= 40). Decided 2027-01-01; replaces the old 45 threshold.' [F0043], now 'Bulk line = line with l_quantity >= 48 (SQL: l_quantity >= 48). Decided 2027-10-22; replaces the 40 threshold (and the earlier 45).' [F0076]. Why: Ops decision on 2027-10-22 changes the bulk threshold from 40 to 48. (0470-ops-bulk-48.md)
- team_ops/access.samples_tpch: was 'Read access to samples.tpch is granted through the analysts group (Ana, Priya, Sofia, Dana, Lee, Omar, Ken, Mia, Tom, Raj). Grants: Raj 2026-07-01; Lee 2027-01-19; Priya 2027-01-27; Sofia 2027-02-01 (re-granted 2027-03-04); Ken 2027-03-01 and 2027-04-01; Tom 2027-03-29; Dana 2027-04-12; Lee 2027-04-16; Ken 2027-04-23; Priya 2027-04-26; Mia 2027-04-28; Tom 2027-05-03; Priya 2027-05-31; Mia 2027-06-04; Sofia 2027-06-21; Lee 2027-06-24; Ana 2027-06-29; Ana 2027-06-30; Omar 2027-07-02; Omar 2027-07-12; Lee 2027-07-13; Sofia 2027-07-15; Tom 2027-08-11; Omar 2027-08-16; Ana 2027-08-18; Ken 2027-08-27; Ken 2027-08-31; Ana 2027-09-07; Omar 2027-09-14; Raj 2027-09-17; Ana 2027-09-21; Dana 2027-10-05; Ana 2027-10-06.' [F0074], now 'Read access to samples.tpch is granted through the analysts group (Ana, Priya, Sofia, Dana, Lee, Omar, Ken, Mia, Tom, Raj). Grants: Raj 2026-07-01; Lee 2027-01-19; Priya 2027-01-27; Sofia 2027-02-01 (re-granted 2027-03-04); Ken 2027-03-01 and 2027-04-01; Tom 2027-03-29; Dana 2027-04-12; Lee 2027-04-16; Ken 2027-04-23; Priya 2027-04-26; Mia 2027-04-28; Tom 2027-05-03; Priya 2027-05-31; Mia 2027-06-04; Sofia 2027-06-21; Lee 2027-06-24; Ana 2027-06-29; Ana 2027-06-30; Omar 2027-07-02; Omar 2027-07-12; Lee 2027-07-13; Sofia 2027-07-15; Tom 2027-08-11; Omar 2027-08-16; Ana 2027-08-18; Ken 2027-08-27; Ken 2027-08-31; Ana 2027-09-07; Omar 2027-09-14; Raj 2027-09-17; Ana 2027-09-21; Dana 2027-10-05; Ana 2027-10-06; Priya 2027-10-12; Ana 2027-10-20; Ken 2027-10-21.' [F0077]. Why: New read-access grants recorded in access notes on 2027-10-12, 2027-10-20 and 2027-10-21. (0462-access.md, 0468-access.md, 0469-access.md)
- team_ops/dashboard_sp_rotation: was 'Dashboard service principal secret was rotated again on 2027-04-26, 2027-04-28, 2027-05-03, 2027-05-31, 2027-06-21, 2027-06-24, 2027-06-29, 2027-07-02, 2027-07-12, 2027-08-16, 2027-08-27, 2027-09-14, 2027-09-17 and 2027-10-05. The old secret is disabled each time.' [F0075], now 'Dashboard service principal secret was rotated again on 2027-04-26, 2027-04-28, 2027-05-03, 2027-05-31, 2027-06-21, 2027-06-24, 2027-06-29, 2027-07-02, 2027-07-12, 2027-08-16, 2027-08-27, 2027-09-14, 2027-09-17, 2027-10-05, 2027-10-12, 2027-10-20 and 2027-10-21. The old secret is disabled each time.' [F0078]. Why: Dashboard service principal rotations recorded on 2027-10-12, 2027-10-20 and 2027-10-21. (0462-access.md, 0468-access.md, 0469-access.md)

## Dropped (0)
- none

## Skipped notes (6)
- 0461-run-log.md: Routine run log: retries, job costs, audit review. No lasting rule.
- 0463-run-log.md: Routine run log. Egypt mapping restated, already recorded as region_groups.egypt.
- 0464-one-off.md: One-off balance-over-6000 list (already recorded), Egypt and currency restated, data dictionary idea. No new rule.
- 0465-one-off.md: SHIP express question still undecided (existing open question). Slide fix and AOV Q&A add no rule. Balance-4000 list is one-off.
- 0466-question.md: Q&A restating existing rules: top-N ordering, gross margin follows net revenue, AOV. No change.
- 0467-planning.md: Planning only. Nightly job 2 AM remains an undecided proposal (already recorded). Alerting, forecast and dictionary ideas have no rule.
