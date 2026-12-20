# Changes in checkpoint v46

Risk: **review**

Rolls up 10 notes, through 0460. 10 ops. Topics touched: team_ops. checkpoint.md is about 1796 of 2000 tokens.

## New topics (0)
- none

## Added (0)
- none

## Updated (2)
- team_ops/access.samples_tpch: was 'Read access to samples.tpch is granted through the analysts group (Ana, Priya, Sofia, Dana, Lee, Omar, Ken, Mia, Tom, Raj). Grants: Raj 2026-07-01; Lee 2027-01-19; Priya 2027-01-27; Sofia 2027-02-01 (re-granted 2027-03-04); Ken 2027-03-01 and 2027-04-01; Tom 2027-03-29; Dana 2027-04-12; Lee 2027-04-16; Ken 2027-04-23; Priya 2027-04-26; Mia 2027-04-28; Tom 2027-05-03; Priya 2027-05-31; Mia 2027-06-04; Sofia 2027-06-21; Lee 2027-06-24; Ana 2027-06-29; Ana 2027-06-30; Omar 2027-07-02; Omar 2027-07-12; Lee 2027-07-13; Sofia 2027-07-15; Tom 2027-08-11; Omar 2027-08-16; Ana 2027-08-18; Ken 2027-08-27; Ken 2027-08-31; Ana 2027-09-07; Omar 2027-09-14; Raj 2027-09-17; Ana 2027-09-21.' [F0071], now 'Read access to samples.tpch is granted through the analysts group (Ana, Priya, Sofia, Dana, Lee, Omar, Ken, Mia, Tom, Raj). Grants: Raj 2026-07-01; Lee 2027-01-19; Priya 2027-01-27; Sofia 2027-02-01 (re-granted 2027-03-04); Ken 2027-03-01 and 2027-04-01; Tom 2027-03-29; Dana 2027-04-12; Lee 2027-04-16; Ken 2027-04-23; Priya 2027-04-26; Mia 2027-04-28; Tom 2027-05-03; Priya 2027-05-31; Mia 2027-06-04; Sofia 2027-06-21; Lee 2027-06-24; Ana 2027-06-29; Ana 2027-06-30; Omar 2027-07-02; Omar 2027-07-12; Lee 2027-07-13; Sofia 2027-07-15; Tom 2027-08-11; Omar 2027-08-16; Ana 2027-08-18; Ken 2027-08-27; Ken 2027-08-31; Ana 2027-09-07; Omar 2027-09-14; Raj 2027-09-17; Ana 2027-09-21; Dana 2027-10-05; Ana 2027-10-06.' [F0074]. Why: New read-access grants: Dana on 2027-10-05 (0457) and Ana on 2027-10-06 (0458), both through the analysts group. (0457-access.md, 0458-standup.md)
- team_ops/dashboard_sp_rotation: was 'Dashboard service principal secret was rotated again on 2027-04-26, 2027-04-28, 2027-05-03, 2027-05-31, 2027-06-21, 2027-06-24, 2027-06-29, 2027-07-02, 2027-07-12, 2027-08-16, 2027-08-27, 2027-09-14 and 2027-09-17. The old secret is disabled each time.' [F0072], now 'Dashboard service principal secret was rotated again on 2027-04-26, 2027-04-28, 2027-05-03, 2027-05-31, 2027-06-21, 2027-06-24, 2027-06-29, 2027-07-02, 2027-07-12, 2027-08-16, 2027-08-27, 2027-09-14, 2027-09-17 and 2027-10-05. The old secret is disabled each time.' [F0075]. Why: Dashboard service principal rotated again on 2027-10-05; old secret disabled. (0457-access.md)

## Dropped (0)
- none

## Skipped notes (8)
- 0451-question.md: Q&A restating existing rules (top-N ties, customer region, date basis). Job runs routine. No new rule.
- 0452-run-log.md: Routine run log: row counts matched, DQ passed, demo rescheduled. No lasting rule or access change.
- 0453-run-log.md: Routine run log and a retry. Egypt stays on the nation table (already recorded in region_groups.egypt). Timeout was a test query.
- 0454-standup.md: Standup logistics and pairing. Calendar-year slide mistake corrected; no rule change.
- 0455-one-off.md: One-off balance-over-6000 marketing list; does not define priority accounts (already covered by priority_accounts.definition). Currency and region rules already recorded.
- 0456-planning.md: Nightly job move to 2 AM is still a discussion, so proposal.nightly_job_time stays unchanged. Other items are planning only.
- 0459-run-log.md: Routine run log: retry, DQ passed, row counts matched. Egypt and region rules already recorded. No new rule.
- 0460-one-off.md: SHIP-as-express question has no decision, so the current rule (question.ship_as_express) stays. Currency and one-off list notes are already recorded.
