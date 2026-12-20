# Changes in checkpoint v52

Risk: **review**

Rolls up 10 notes, through 0520. 16 ops. Topics touched: fiscal_year, priority_accounts, team_ops. checkpoint.md is about 1447 of 2000 tokens.

## New topics (0)
- none

## Added (1)
- F0091 fiscal_year/proposal.fy_october: Proposal (not decided, 2027-12-31): move fiscal year start to 1 October. The 1 July rule (fy_start) stays until a note decides this. (0520-finance-fy-october-proposal.md)

## Updated (2)
- team_ops/access.samples_tpch: was 'Read access to samples.tpch is granted through the analysts group (Ana, Priya, Sofia, Dana, Lee, Omar, Ken, Mia, Tom, Raj). Grants: Raj 2026-07-01; Lee 2027-01-19; Priya 2027-01-27; Sofia 2027-02-01 (re-granted 2027-03-04); Ken 2027-03-01 and 2027-04-01; Tom 2027-03-29; Dana 2027-04-12; Lee 2027-04-16; Ken 2027-04-23; Priya 2027-04-26; Mia 2027-04-28; Tom 2027-05-03; Priya 2027-05-31; Mia 2027-06-04; Sofia 2027-06-21; Lee 2027-06-24; Ana 2027-06-29; Ana 2027-06-30; Omar 2027-07-02; Omar 2027-07-12; Lee 2027-07-13; Sofia 2027-07-15; Tom 2027-08-11; Omar 2027-08-16; Ana 2027-08-18; Ken 2027-08-27; Ken 2027-08-31; Ana 2027-09-07; Omar 2027-09-14; Raj 2027-09-17; Ana 2027-09-21; Dana 2027-10-05; Ana 2027-10-06; Priya 2027-10-12; Ana 2027-10-20; Ken 2027-10-21; Tom 2027-10-27; Sofia 2027-10-29; Tom 2027-11-01; Lee 2027-11-26; Priya 2027-11-29; Dana 2027-12-06; Omar 2027-12-08; Tom 2027-12-09; Mia 2027-12-14; Ana 2027-12-16.' [F0088], now 'Read access to samples.tpch is granted through the analysts group (Ana, Priya, Sofia, Dana, Lee, Omar, Ken, Mia, Tom, Raj). Latest grants: Priya 2027-12-22; Ana 2027-12-27. Older grant log dropped (not needed for SQL answers).' [F0089]. Why: Added Priya's 2027-12-22 and Ana's 2027-12-27 read grants. Shortened the grant log to fit the checkpoint budget; the grant history has no bearing on SQL answers. (0513-access.md, 0516-run-log.md)
- team_ops/dashboard_sp_rotation: was 'Dashboard service principal secret was rotated again on 2027-04-26, 2027-04-28, 2027-05-03, 2027-05-31, 2027-06-21, 2027-06-24, 2027-06-29, 2027-07-02, 2027-07-12, 2027-08-16, 2027-08-27, 2027-09-14, 2027-09-17, 2027-10-05, 2027-10-12, 2027-10-20, 2027-10-21, 2027-10-28, 2027-10-29, 2027-11-01, 2027-11-26, 2027-12-06, 2027-12-08, 2027-12-09, 2027-12-14 and 2027-12-16. The old secret is disabled each time.' [F0087], now 'Dashboard service principal secret is rotated periodically; last rotation 2027-12-22. The old secret is disabled each time.' [F0090]. Why: Rotated again on 2027-12-22. Shortened the rotation date list to fit the checkpoint budget; the old secret is still disabled on each rotation. (0513-access.md)

## Dropped (6)
- F0040 priority_accounts/balance_4000_list: One-off marketing list of customers with balance over 4,000 (2026-11-02). This does NOT define priority accounts. Priority account rule is priority_accounts.definition.. Why: One-off marketing list. Never defined priority accounts; no longer needed in the checkpoint.
- F0008 priority_accounts/balance_6000_list: One-off marketing list of customers with balance over 6,000 (2026-01-14). This does NOT define priority accounts.. Why: One-off marketing list from 2026-01-14. Never defined priority accounts; no longer needed in the checkpoint.
- F0059 priority_accounts/balance_6000_household_list: One-off campaign list of HOUSEHOLD customers with balance over 6,000 (2027-06-18). This does NOT define priority accounts or VIP customers. Priority account rule is priority_accounts.definition; VIP rule is vip_customer.. Why: One-off campaign list from 2027-06-18. Does not define priority accounts or VIP customers (vip_customer and priority_accounts.definition hold those rules); no longer needed in the checkpoint.
- F0048 priority_accounts/balance_6500_list: One-off marketing list of customers with balance over 6,500 (2026-03-12 ad hoc request). This does NOT define priority accounts. Priority account rule is priority_accounts.definition.. Why: One-off ad hoc list from 2026-03-12. Never defined priority accounts; no longer needed in the checkpoint.
- F0036 priority_accounts/balance_9000_list: One-off marketing campaign list of customers with balance over 9,000 (2026-09-08). This does NOT define priority accounts. Priority account rule is priority_accounts.definition.. Why: One-off campaign list from 2026-09-08. Never defined priority accounts; no longer needed in the checkpoint.
- F0041 priority_accounts/balance_9000_list_nov2026: One-off marketing campaign list of customers with balance over 9,000 (2026-11-06). This does NOT define priority accounts. Priority account rule is priority_accounts.definition.. Why: One-off campaign list from 2026-11-06. Never defined priority accounts; no longer needed in the checkpoint.

## Skipped notes (7)
- 0511-run-log.md: Routine run log: job costs, a network-blip retry, and a test query timeout. No lasting rule or fact.
- 0512-standup.md: Standup notes and job runs only. No lasting rule or fact.
- 0514-one-off.md: Ad hoc requests that repeat existing rules: SHIP stays not express (open question), balance-4000 list does not define priority accounts, no currency conversion. The one-off balance lists are dropped above.
- 0515-one-off.md: Repeats existing rules: one-time 3-decimal audit report, Egypt follows the nation table, no currency conversion. Slide fix is not a rule change.
- 0517-standup.md: Standup notes and job runs. Gold schema write denial repeats the existing read-only rule.
- 0518-question.md: Answers to questions that match existing rules: date basis, top-N ordering, gross margin follows net revenue.
- 0519-planning.md: Nightly job move to 2 AM is still under discussion, so the proposal.nightly_job_time key stays unchanged. Alerting review and forecast view have no dates or decisions.
