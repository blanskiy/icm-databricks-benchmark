# Changes in checkpoint v39

Risk: **review**

Rolls up 10 notes, through 0390. 8 ops. Topics touched: team_ops. checkpoint.md is about 1702 of 2000 tokens.

## New topics (0)
- none

## Added (0)
- none

## Updated (2)
- team_ops/access.samples_tpch: was 'Read access to samples.tpch is granted through the analysts group (Ana, Priya, Sofia, Dana, Lee, Omar, Ken, Mia, Tom, Raj). Grants: Raj 2026-07-01; Lee 2027-01-19; Priya 2027-01-27; Sofia 2027-02-01 (re-granted 2027-03-04); Ken 2027-03-01 and 2027-04-01; Tom 2027-03-29; Dana 2027-04-12; Lee 2027-04-16; Ken 2027-04-23; Priya 2027-04-26; Mia 2027-04-28; Tom 2027-05-03; Priya 2027-05-31; Mia 2027-06-04.' [F0058], now 'Read access to samples.tpch is granted through the analysts group (Ana, Priya, Sofia, Dana, Lee, Omar, Ken, Mia, Tom, Raj). Grants: Raj 2026-07-01; Lee 2027-01-19; Priya 2027-01-27; Sofia 2027-02-01 (re-granted 2027-03-04); Ken 2027-03-01 and 2027-04-01; Tom 2027-03-29; Dana 2027-04-12; Lee 2027-04-16; Ken 2027-04-23; Priya 2027-04-26; Mia 2027-04-28; Tom 2027-05-03; Priya 2027-05-31; Mia 2027-06-04; Sofia 2027-06-21; Lee 2027-06-24; Ana 2027-06-29; Ana 2027-06-30; Omar 2027-07-02.' [F0060]. Why: Access grants recorded in the 2027-06-21 to 2027-07-02 notes (Sofia, Lee, Ana twice, Omar). (0381-access.md, 0384-access.md, 0387-access.md, 0388-run-log.md, 0390-access.md)
- team_ops/dashboard_sp_rotation: was 'Dashboard service principal secret was rotated again on 2027-04-26, 2027-04-28, 2027-05-03 and 2027-05-31. The old secret is disabled each time.' [F0057], now 'Dashboard service principal secret was rotated again on 2027-04-26, 2027-04-28, 2027-05-03, 2027-05-31, 2027-06-21, 2027-06-24, 2027-06-29 and 2027-07-02. The old secret is disabled each time.' [F0061]. Why: Secret rotations noted on 2027-06-21, 2027-06-24, 2027-06-29 and 2027-07-02. (0381-access.md, 0384-access.md, 0387-access.md, 0390-access.md)

## Dropped (0)
- none

## Skipped notes (6)
- 0382-one-off.md: Calendar-vs-fiscal slide fix, 3-decimal audit sample (rounding rule unchanged), euro request (no currency conversion), row counts. All already in ledger. Job runs routine.
- 0383-one-off.md: Balance over 4,000 list is a one-off; already recorded as balance_4000_list. Does not change priority accounts. Currency and retry notes are routine.
- 0385-one-off.md: Euro request, Egypt mapping (already recorded as egypt), balance over 6,000 one-off list (already recorded), 3-decimal audit sample, calendar-year slide. Forecast view has no dates or decision.
- 0386-question.md: Q&A restating existing rules: customer region basis, gross margin follows net revenue, top-N ordering, ship vs order date. AOV definition lives in metrics.md and is not stated here. Data dictionary idea is not a rule.
- 0389-one-off.md: Euro request, Egypt mapping, balance over 6,500 one-off list (already recorded as balance_6500_list), 3-decimal audit sample, dashboard difference explanation. No rule change.
- 0388-run-log.md: Run log only (job timings, warehouse auto-stop, DQ pass). Ana's access grant is recorded via access.samples_tpch. The nightly job time proposal is not decided, so proposal.nightly_job_time stays unchanged.
