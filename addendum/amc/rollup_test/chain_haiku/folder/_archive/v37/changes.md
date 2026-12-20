# Changes in checkpoint v37

Risk: **review**

Rolls up 10 notes, through 0370. 11 ops. Topics touched: team_ops. checkpoint.md is about 1603 of 2000 tokens.

## New topics (0)
- none

## Added (0)
- none

## Updated (3)
- team_ops/access.samples_tpch: was 'Read access to samples.tpch is granted through the analysts group (Ana, Priya, Sofia, Dana, Lee, Omar, Ken, Mia, Tom, Raj). Grants: Raj 2026-07-01; Lee 2027-01-19; Priya 2027-01-27; Sofia 2027-02-01 (re-granted 2027-03-04); Ken 2027-03-01 and 2027-04-01; Tom 2027-03-29; Dana 2027-04-12; Lee 2027-04-16; Ken 2027-04-23; Priya 2027-04-26; Mia 2027-04-28; Tom 2027-05-03.' [F0053], now 'Read access to samples.tpch is granted through the analysts group (Ana, Priya, Sofia, Dana, Lee, Omar, Ken, Mia, Tom, Raj). Grants: Raj 2026-07-01; Lee 2027-01-19; Priya 2027-01-27; Sofia 2027-02-01 (re-granted 2027-03-04); Ken 2027-03-01 and 2027-04-01; Tom 2027-03-29; Dana 2027-04-12; Lee 2027-04-16; Ken 2027-04-23; Priya 2027-04-26; Mia 2027-04-28; Tom 2027-05-03; Priya 2027-05-31.' [F0056]. Why: Priya was granted samples.tpch read access on 2027-05-31 through the analysts group. (0366-access.md)
- team_ops/dashboard_sp_rotation: was 'Dashboard service principal secret was rotated again on 2027-04-26, 2027-04-28 and 2027-05-03. The old secret is disabled each time.' [F0054], now 'Dashboard service principal secret was rotated again on 2027-04-26, 2027-04-28, 2027-05-03 and 2027-05-31. The old secret is disabled each time.' [F0057]. Why: Dashboard service principal was rotated again on 2027-05-31; old secret disabled. (0366-access.md)
- team_ops/access.samples_tpch: was 'Read access to samples.tpch is granted through the analysts group (Ana, Priya, Sofia, Dana, Lee, Omar, Ken, Mia, Tom, Raj). Grants: Raj 2026-07-01; Lee 2027-01-19; Priya 2027-01-27; Sofia 2027-02-01 (re-granted 2027-03-04); Ken 2027-03-01 and 2027-04-01; Tom 2027-03-29; Dana 2027-04-12; Lee 2027-04-16; Ken 2027-04-23; Priya 2027-04-26; Mia 2027-04-28; Tom 2027-05-03; Priya 2027-05-31.' [F0056], now 'Read access to samples.tpch is granted through the analysts group (Ana, Priya, Sofia, Dana, Lee, Omar, Ken, Mia, Tom, Raj). Grants: Raj 2026-07-01; Lee 2027-01-19; Priya 2027-01-27; Sofia 2027-02-01 (re-granted 2027-03-04); Ken 2027-03-01 and 2027-04-01; Tom 2027-03-29; Dana 2027-04-12; Lee 2027-04-16; Ken 2027-04-23; Priya 2027-04-26; Mia 2027-04-28; Tom 2027-05-03; Priya 2027-05-31; Mia 2027-06-04.' [F0058]. Why: Mia was granted samples.tpch read access on 2027-06-04 through the analysts group. (0370-planning.md)

## Dropped (0)
- none

## Skipped notes (8)
- 0361-standup.md: Standup and job-run table only. The 3-decimal audit rounding is a one-off already recorded (one_off_3_decimals).
- 0362-planning.md: Planning only. Gross margin basis, forecast view and data dictionary add no new rule. Gross margin already follows net_revenue.definition.
- 0363-one-off.md: Egypt, SHIP-as-express, currency, 3-decimal and fiscal/calendar items are already recorded or unchanged. No rule change.
- 0364-one-off.md: Balance-over-6500 marketing list is already recorded as balance_6500_list and is not a priority rule. Other items unchanged.
- 0365-question.md: Region basis, top-10 ranking and gross margin answers repeat existing rules. The AOV definition lives in metrics.md, which is not in this ledger.
- 0367-run-log.md: Run log: retry success, job runtime and DBU cost, and top-10 ranking (already recorded). No lasting rule.
- 0368-planning.md: Nightly job move to 2 AM is still a proposal with no decision (proposal.nightly_job_time stays). Balance-over-6000 list is already recorded as balance_6000_list.
- 0369-planning.md: Planning and standup logistics only. No rule or access change.
