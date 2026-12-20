# Changes in checkpoint v45

Risk: **review**

Rolls up 10 notes, through 0450. 9 ops. Topics touched: markets, team_ops. checkpoint.md is about 1785 of 2000 tokens.

## New topics (0)
- none

## Added (0)
- none

## Updated (3)
- team_ops/access.samples_tpch: was 'Read access to samples.tpch is granted through the analysts group (Ana, Priya, Sofia, Dana, Lee, Omar, Ken, Mia, Tom, Raj). Grants: Raj 2026-07-01; Lee 2027-01-19; Priya 2027-01-27; Sofia 2027-02-01 (re-granted 2027-03-04); Ken 2027-03-01 and 2027-04-01; Tom 2027-03-29; Dana 2027-04-12; Lee 2027-04-16; Ken 2027-04-23; Priya 2027-04-26; Mia 2027-04-28; Tom 2027-05-03; Priya 2027-05-31; Mia 2027-06-04; Sofia 2027-06-21; Lee 2027-06-24; Ana 2027-06-29; Ana 2027-06-30; Omar 2027-07-02; Omar 2027-07-12; Lee 2027-07-13; Sofia 2027-07-15; Tom 2027-08-11; Omar 2027-08-16; Ana 2027-08-18; Ken 2027-08-27; Ken 2027-08-31; Ana 2027-09-07.' [F0070], now 'Read access to samples.tpch is granted through the analysts group (Ana, Priya, Sofia, Dana, Lee, Omar, Ken, Mia, Tom, Raj). Grants: Raj 2026-07-01; Lee 2027-01-19; Priya 2027-01-27; Sofia 2027-02-01 (re-granted 2027-03-04); Ken 2027-03-01 and 2027-04-01; Tom 2027-03-29; Dana 2027-04-12; Lee 2027-04-16; Ken 2027-04-23; Priya 2027-04-26; Mia 2027-04-28; Tom 2027-05-03; Priya 2027-05-31; Mia 2027-06-04; Sofia 2027-06-21; Lee 2027-06-24; Ana 2027-06-29; Ana 2027-06-30; Omar 2027-07-02; Omar 2027-07-12; Lee 2027-07-13; Sofia 2027-07-15; Tom 2027-08-11; Omar 2027-08-16; Ana 2027-08-18; Ken 2027-08-27; Ken 2027-08-31; Ana 2027-09-07; Omar 2027-09-14; Raj 2027-09-17; Ana 2027-09-21.' [F0071]. Why: New read-access grants logged: Omar 2027-09-14, Raj 2027-09-17, Ana 2027-09-21. (0442-access.md, 0445-access.md, 0447-access.md)
- team_ops/dashboard_sp_rotation: was 'Dashboard service principal secret was rotated again on 2027-04-26, 2027-04-28, 2027-05-03, 2027-05-31, 2027-06-21, 2027-06-24, 2027-06-29, 2027-07-02, 2027-07-12, 2027-08-16 and 2027-08-27. The old secret is disabled each time.' [F0067], now 'Dashboard service principal secret was rotated again on 2027-04-26, 2027-04-28, 2027-05-03, 2027-05-31, 2027-06-21, 2027-06-24, 2027-06-29, 2027-07-02, 2027-07-12, 2027-08-16, 2027-08-27, 2027-09-14 and 2027-09-17. The old secret is disabled each time.' [F0072]. Why: Rotations logged on 2027-09-14 and 2027-09-17. (0442-access.md, 0445-access.md)
- markets/core_markets: was 'Core markets = customer nation IN ('UNITED STATES','GERMANY','JAPAN','CHINA'). Core market questions use the customer's nation. INDIA is not core.' [F0038], now 'Core markets = customer nation IN ('UNITED STATES','GERMANY','CHINA'). Core market questions use the customer's nation. JAPAN is not core (removed 2027-09-24). INDIA is not core.' [F0073]. Why: Decided 2027-09-24: JAPAN leaves the core markets. (0450-strategy-core-no-japan.md)

## Dropped (0)
- none

## Skipped notes (6)
- 0441-standup.md: Standup notes, job runs and reminders. No lasting business rule or access change.
- 0443-standup.md: Standup notes and job runs. No lasting rule change.
- 0444-planning.md: Nightly job 2 AM is still under discussion; the proposal key stays as is until a decision is recorded. Other items are planning chatter.
- 0446-one-off.md: Restates existing rules: one-time 3-decimal audit report, SHIP still not express (no decision), balance-4000 list is not the priority rule, Egypt stays per nation table. Nothing new.
- 0448-planning.md: Nightly job proposal still undecided. Calendar-vs-fiscal year slide fix, and the rule is unchanged.
- 0449-question.md: User Q&A that restates existing rules: gross margin follows net revenue, top-N ties by key, region is the customer's location, AOV definition in metrics.md.
