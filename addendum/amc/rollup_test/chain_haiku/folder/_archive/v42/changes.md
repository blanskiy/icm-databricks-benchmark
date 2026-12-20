# Changes in checkpoint v42

Risk: **review**

Rolls up 10 notes, through 0420. 10 ops. Topics touched: orders, team_ops. checkpoint.md is about 1720 of 2000 tokens.

## New topics (0)
- none

## Added (0)
- none

## Updated (2)
- orders/large_order: was 'Large order = order with o_totalprice over 350000 (SQL: o_totalprice > 350000). Decided 2026-09-11; replaces the old 300000 threshold. Use for every large-orders question.' [F0037], now 'Large order = order with o_totalprice over 250000 (SQL: o_totalprice > 250000). Decided 2027-08-13; replaces the 350000 threshold. Use for every large-orders question.' [F0065]. Why: Decision 2027-08-13: large order threshold lowered from 350,000 to 250,000. (0420-sales-large-250k.md)
- team_ops/access.samples_tpch: was 'Read access to samples.tpch is granted through the analysts group (Ana, Priya, Sofia, Dana, Lee, Omar, Ken, Mia, Tom, Raj). Grants: Raj 2026-07-01; Lee 2027-01-19; Priya 2027-01-27; Sofia 2027-02-01 (re-granted 2027-03-04); Ken 2027-03-01 and 2027-04-01; Tom 2027-03-29; Dana 2027-04-12; Lee 2027-04-16; Ken 2027-04-23; Priya 2027-04-26; Mia 2027-04-28; Tom 2027-05-03; Priya 2027-05-31; Mia 2027-06-04; Sofia 2027-06-21; Lee 2027-06-24; Ana 2027-06-29; Ana 2027-06-30; Omar 2027-07-02; Omar 2027-07-12; Lee 2027-07-13; Sofia 2027-07-15.' [F0063], now 'Read access to samples.tpch is granted through the analysts group (Ana, Priya, Sofia, Dana, Lee, Omar, Ken, Mia, Tom, Raj). Grants: Raj 2026-07-01; Lee 2027-01-19; Priya 2027-01-27; Sofia 2027-02-01 (re-granted 2027-03-04); Ken 2027-03-01 and 2027-04-01; Tom 2027-03-29; Dana 2027-04-12; Lee 2027-04-16; Ken 2027-04-23; Priya 2027-04-26; Mia 2027-04-28; Tom 2027-05-03; Priya 2027-05-31; Mia 2027-06-04; Sofia 2027-06-21; Lee 2027-06-24; Ana 2027-06-29; Ana 2027-06-30; Omar 2027-07-02; Omar 2027-07-12; Lee 2027-07-13; Sofia 2027-07-15; Tom 2027-08-11.' [F0066]. Why: Tom granted read access to samples.tpch on 2027-08-11 through the analysts group. (0418-question.md)

## Dropped (0)
- none

## Skipped notes (8)
- 0411-planning.md: Routine planning and job runs. Nightly job 2 AM move is still a proposal under discussion; proposal.nightly_job_time stays unchanged.
- 0412-one-off.md: Restates existing rules (Egypt follows nation table, SHIP not express, no currency conversion). Job runs only.
- 0413-question.md: Restates existing rules (gross margin follows net revenue, customer region, top-N ties, no currency conversion). Routine job runs.
- 0414-planning.md: Routine planning, data quality check and job runs. Nothing lasting.
- 0415-question.md: Routine questions restating existing rules and job runs. Nothing lasting.
- 0416-standup.md: Standup logistics, staffing and job runs. Nothing lasting for the ledger.
- 0417-planning.md: Routine planning and job runs. Nothing lasting.
- 0419-one-off.md: Slide fix with no rule change; restates no-currency-conversion and SHIP-not-express rules. Job runs only.
