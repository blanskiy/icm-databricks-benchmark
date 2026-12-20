# Changes in checkpoint v54

Risk: **review**

Rolls up 10 notes, through 0540. 11 ops. Topics touched: rounding_output, team_ops. checkpoint.md is about 1546 of 2000 tokens.

## New topics (0)
- none

## Added (2)
- F0097 rounding_output/rate_decimals: Rates (on-time rate, return rate, shares) are rounded to 3 decimals (was 4). Money rounding (money_decimals) is separate. Decided 2028-01-28 by Dana and Ken. (0540-finance-rate-decimals.md)
- F0098 team_ops/query_owner_tag: Tag every query in the shared folder with an owner. (0539-standup.md)

## Updated (3)
- team_ops/access.samples_tpch: was 'Read access to samples.tpch is granted through the analysts group (Ana, Priya, Sofia, Dana, Lee, Omar, Ken, Mia, Tom, Raj). Latest grants: Priya 2027-12-22; Ana 2027-12-27; Sofia 2028-01-11; Ken 2028-01-12. Older grant log dropped (not needed for SQL answers).' [F0092], now 'Read access to samples.tpch is granted through the analysts group (Ana, Priya, Sofia, Dana, Lee, Omar, Ken, Mia, Tom, Raj). Latest grants: Mia 2028-01-17; Ana 2028-01-21; Sofia 2028-01-11; Ken 2028-01-12; Priya 2027-12-22. Older grant log dropped (not needed for SQL answers).' [F0094]. Why: New grants: Mia 2028-01-17 and Ana 2028-01-21. (0531-access.md, 0535-access.md)
- team_ops/access.gold_schema: was 'Analysts are read-only on the gold schema. Write access was denied.' [F0010], now 'Analysts are read-only on the gold schema. Write access denied (Raj 2028-01-17, Sofia 2028-01-21).' [F0095]. Why: Write-access requests denied again; read-only rule unchanged. (0531-access.md, 0535-access.md)
- team_ops/dashboard_sp_rotation: was 'Dashboard service principal secret is rotated periodically; last rotation 2028-01-14 (previous: 2028-01-12, 2027-12-22). The old secret is disabled each time.' [F0093], now 'Dashboard service principal secret is rotated periodically; last rotation 2028-01-21 (previous: 2028-01-17, 2028-01-14, 2027-12-22). The old secret is disabled each time.' [F0096]. Why: Two new rotations reported (2028-01-17 and 2028-01-21). (0531-access.md, 0535-access.md)

## Dropped (0)
- none

## Skipped notes (6)
- 0532-standup.md: Standup and schedule items. SHIP express question still has no decision; current rule kept, no change.
- 0533-run-log.md: Run log. Auto-stop and job cost are routine; the 40-minute config is unchanged. Forecast view has no dates.
- 0534-one-off.md: One-off marketing list (does not change priority rule). Euro request confirms no currency conversion (already recorded). Slide fix and data dictionary idea have no rule change.
- 0536-one-off.md: One-off 3-decimal audit report (normal rounding unchanged); Egypt follows nation table (already recorded); one-off marketing list; routine job run.
- 0537-planning.md: Planning. Nightly job move to 2 AM is still a proposal, undecided; proposal.nightly_job_time unchanged. Top-10 rule already recorded.
- 0538-standup.md: Standup and logistics only. Top-10 rule already recorded; no new rule.
