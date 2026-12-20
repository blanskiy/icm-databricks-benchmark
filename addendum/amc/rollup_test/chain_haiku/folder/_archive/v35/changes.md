# Changes in checkpoint v35

Risk: **review**

Rolls up 10 notes, through 0350. 9 ops. Topics touched: team_ops. checkpoint.md is about 1580 of 2000 tokens.

## New topics (0)
- none

## Added (0)
- none

## Updated (2)
- team_ops/access.samples_tpch: was 'Read access to samples.tpch is granted through the analysts group (Ana, Priya, Sofia, Dana, Lee, Omar, Ken, Mia, Tom, Raj). Grants: Raj 2026-07-01; Lee 2027-01-19; Priya 2027-01-27; Sofia 2027-02-01 (re-granted 2027-03-04); Ken 2027-03-01 and 2027-04-01; Tom 2027-03-29; Dana 2027-04-12; Lee 2027-04-16; Ken 2027-04-23.' [F0052], now 'Read access to samples.tpch is granted through the analysts group (Ana, Priya, Sofia, Dana, Lee, Omar, Ken, Mia, Tom, Raj). Grants: Raj 2026-07-01; Lee 2027-01-19; Priya 2027-01-27; Sofia 2027-02-01 (re-granted 2027-03-04); Ken 2027-03-01 and 2027-04-01; Tom 2027-03-29; Dana 2027-04-12; Lee 2027-04-16; Ken 2027-04-23; Priya 2027-04-26; Mia 2027-04-28; Tom 2027-05-03.' [F0053]. Why: New samples.tpch grants: Priya 2027-04-26, Mia 2027-04-28, Tom 2027-05-03. (0341-access.md, 0343-access.md, 0346-access.md)
- team_ops/dashboard_sp_rotation: was 'Dashboard service principal secret was rotated. The old secret is disabled.' [F0012], now 'Dashboard service principal secret was rotated again on 2027-04-26, 2027-04-28 and 2027-05-03. The old secret is disabled each time.' [F0054]. Why: Repeated rotations recorded with dates; the current secret is the one from the latest rotation. (0341-access.md, 0343-access.md, 0346-access.md)

## Dropped (0)
- none

## Skipped notes (7)
- 0342-run-log.md: Routine run log: orders extract retry, DQ pass, row counts match. No rule change.
- 0344-one-off.md: Restates existing rules (3-decimal one-off, no currency conversion, SHIP not express, fiscal vs calendar year, Egypt per nation table). No new rule.
- 0345-service-urgent-claim.md: Confirms urgent_order rule: '2-HIGH' is not urgent. Already recorded.
- 0347-planning.md: Nightly job 2 AM is still an undecided proposal (already in proposal.nightly_job_time). Data dictionary idea and AOV question have no rule change.
- 0348-planning.md: Nightly job move still undecided. Top-10 nations ranking rule already in top_n_ranking.
- 0349-run-log.md: Routine run log: warehouse auto-stop, orders extract retry, test query timeout, DQ pass. No rule change.
- 0350-run-log.md: Gross margin net of returns is already recorded in gross_margin_basis. Other items are routine.
