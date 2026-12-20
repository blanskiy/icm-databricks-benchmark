# Changes in checkpoint v53

Risk: **review**

Rolls up 10 notes, through 0530. 10 ops. Topics touched: team_ops. checkpoint.md is about 1464 of 2000 tokens.

## New topics (0)
- none

## Added (0)
- none

## Updated (2)
- team_ops/access.samples_tpch: was 'Read access to samples.tpch is granted through the analysts group (Ana, Priya, Sofia, Dana, Lee, Omar, Ken, Mia, Tom, Raj). Latest grants: Priya 2027-12-22; Ana 2027-12-27. Older grant log dropped (not needed for SQL answers).' [F0089], now 'Read access to samples.tpch is granted through the analysts group (Ana, Priya, Sofia, Dana, Lee, Omar, Ken, Mia, Tom, Raj). Latest grants: Priya 2027-12-22; Ana 2027-12-27; Sofia 2028-01-11; Ken 2028-01-12. Older grant log dropped (not needed for SQL answers).' [F0092]. Why: New read grants to Sofia (2028-01-11) and Ken (2028-01-12) recorded as latest grants. (0527-access.md, 0528-access.md)
- team_ops/dashboard_sp_rotation: was 'Dashboard service principal secret is rotated periodically; last rotation 2027-12-22. The old secret is disabled each time.' [F0090], now 'Dashboard service principal secret is rotated periodically; last rotation 2028-01-14 (previous: 2028-01-12, 2027-12-22). The old secret is disabled each time.' [F0093]. Why: Dashboard service principal rotated again on 2028-01-12 and 2028-01-14. (0528-access.md, 0530-access.md)

## Dropped (0)
- none

## Skipped notes (8)
- 0521-standup.md: Standup and job-run table only; no lasting rule or fact. Date-basis question already in other_rules.date_basis.
- 0522-run-log.md: Run log with row counts and job cost; no lasting business rule.
- 0523-one-off.md: Restates existing rules (no currency conversion, SHIP not express, 3-decimal one-off). The marketing balance list is one-off and does not change priority_accounts.definition.
- 0524-planning.md: Nightly job 2 AM is still an undecided proposal (already in proposal.nightly_job_time). No new decision.
- 0525-run-log.md: Claims warehouse auto-stopped after 7 minutes idle 'as configured', which conflicts with warehouse.auto_stop (40 min). Ledger kept unchanged; configuration should be verified.
- 0526-standup.md: Standup logistics and job runs; nothing lasting.
- 0529-planning.md: Nightly job 2 AM is still a proposal; AOV question answered by pointing to metrics.md, which is not in this ledger. No new fact.
- 0527-access.md: Gold-schema write denial and Egypt mapping already recorded; audit review routine. (Grant recorded in access.samples_tpch above.)
