# Changes in checkpoint v57

Risk: **review**

Rolls up 10 notes, through 0570. 7 ops. Topics touched: team_ops. checkpoint.md is about 1594 of 2000 tokens.

## New topics (0)
- none

## Added (0)
- none

## Updated (2)
- team_ops/dashboard_sp_rotation: was 'Dashboard service principal secret is rotated periodically; last rotation 2028-02-24 (previous: 2028-02-23, 2028-02-21, 2028-02-16, 2028-02-08, 2028-01-21, 2028-01-17, 2028-01-14, 2027-12-22). The old secret is disabled each time.' [F0101], now 'Dashboard service principal secret is rotated periodically; last rotation 2028-03-02 (previous: 2028-02-24, 2028-02-23, 2028-02-21, 2028-02-16, 2028-02-08, 2028-01-21, 2028-01-17, 2028-01-14, 2027-12-22). The old secret is disabled each time.' [F0105]. Why: Dashboard service principal was rotated 2028-03-02 (note 0564). (0564-access.md)
- team_ops/access.samples_tpch: was 'Read access to samples.tpch is granted through the analysts group (Ana, Priya, Sofia, Dana, Lee, Omar, Ken, Mia, Tom, Raj). Latest grants: Sofia 2028-02-24; Ana 2028-02-23; Tom 2028-02-11; Dana 2028-02-02; Mia 2028-01-17; Ken 2028-01-12; Priya 2027-12-22. Older grant log dropped (not needed for SQL answers).' [F0102], now 'Read access to samples.tpch is granted through the analysts group (Ana, Priya, Sofia, Dana, Lee, Omar, Ken, Mia, Tom, Raj). Latest grants: Tom 2028-03-10; Dana 2028-03-08; Tom 2028-03-07; Raj 2028-03-03; Omar 2028-03-02; Sofia 2028-02-24; Ana 2028-02-23; Mia 2028-01-17; Ken 2028-01-12; Priya 2027-12-22. Older grant log dropped (not needed for SQL answers).' [F0106]. Why: New samples.tpch grants: Omar 03-02, Raj 03-03, Tom 03-07, Dana 03-08, Tom 03-10. (0564-access.md, 0565-access.md, 0567-standup.md, 0568-question.md, 0570-standup.md)

## Dropped (0)
- none

## Skipped notes (5)
- 0561-one-off.md: One-off audit report, SHIP-as-express question still undecided, one-off marketing list (does not change priority rule), Egypt and rounding already recorded. Nothing new.
- 0562-planning.md: Planning only: forecast view with no dates, alert review next month, backlog counts, one-off network retry. Nothing lasting.
- 0563-planning.md: Nightly job move to 2 AM is still under discussion; already recorded as proposal.nightly_job_time. Other items are routine.
- 0566-standup.md: Routine standup: laptop policy (sent to IT), pairing, cover arrangements, and ship vs order date explanation (already in date_basis). Nothing new.
- 0569-question.md: Repeats existing rules: top-N ordering (top_n_ranking) and customer-based region (region_basis). Nothing new.
