# Changes in checkpoint v56

Risk: **review**

Rolls up 10 notes, through 0560. 8 ops. Topics touched: priority_accounts, team_ops. checkpoint.md is about 1579 of 2000 tokens.

## New topics (0)
- none

## Added (0)
- none

## Updated (4)
- team_ops/dashboard_sp_rotation: was 'Dashboard service principal secret is rotated periodically; last rotation 2028-02-08 (previous: 2028-01-21, 2028-01-17, 2028-01-14, 2027-12-22). The old secret is disabled each time.' [F0100], now 'Dashboard service principal secret is rotated periodically; last rotation 2028-02-24 (previous: 2028-02-23, 2028-02-21, 2028-02-16, 2028-02-08, 2028-01-21, 2028-01-17, 2028-01-14, 2027-12-22). The old secret is disabled each time.' [F0101]. Why: Dashboard service principal was rotated again on 2028-02-16, 2028-02-21, 2028-02-23 and 2028-02-24. (0553-access.md, 0556-run-log.md, 0558-access.md, 0559-access.md)
- team_ops/access.samples_tpch: was 'Read access to samples.tpch is granted through the analysts group (Ana, Priya, Sofia, Dana, Lee, Omar, Ken, Mia, Tom, Raj). Latest grants: Tom 2028-02-11; Dana 2028-02-02; Mia 2028-01-17; Ana 2028-01-21; Sofia 2028-01-11; Ken 2028-01-12; Priya 2027-12-22. Older grant log dropped (not needed for SQL answers).' [F0099], now 'Read access to samples.tpch is granted through the analysts group (Ana, Priya, Sofia, Dana, Lee, Omar, Ken, Mia, Tom, Raj). Latest grants: Sofia 2028-02-24; Ana 2028-02-23; Tom 2028-02-11; Dana 2028-02-02; Mia 2028-01-17; Ken 2028-01-12; Priya 2027-12-22. Older grant log dropped (not needed for SQL answers).' [F0102]. Why: New read grants: Ana on 2028-02-23 and Sofia on 2028-02-24. (0558-access.md, 0559-access.md)
- team_ops/access.gold_schema: was 'Analysts are read-only on the gold schema. Write access denied (Raj 2028-01-17, Sofia 2028-01-21).' [F0095], now 'Analysts are read-only on the gold schema. Write requests denied (Raj 2028-01-17, Sofia 2028-01-21, Ana 2028-02-16, Ana 2028-02-22, Sofia 2028-02-23, Ana 2028-02-24).' [F0103]. Why: Further gold-schema write requests were denied; read-only rule unchanged. (0553-access.md, 0557-standup.md, 0558-access.md, 0559-access.md)
- priority_accounts/definition: was 'Priority account = customer with c_acctbal > 8000 (SQL: c_acctbal > 8000) AND c_mktsegment IN ('BUILDING','MACHINERY','AUTOMOBILE'). Decided 2027-02-26; replaces the 2026-05-08 rule (balance > 7000, segments BUILDING and MACHINERY only).' [F0046], now 'Priority account = customer with c_acctbal > 8000 (SQL: c_acctbal > 8000) AND c_mktsegment IN ('BUILDING','AUTOMOBILE') (SQL: c_mktsegment IN ('BUILDING','AUTOMOBILE')). MACHINERY is not a priority segment.' [F0104]. Why: Decided 2028-02-25 by Lee and Raj: MACHINERY leaves the priority segments. Balance threshold stays over 8000. (0560-accounts-priority-no-machinery.md)

## Dropped (0)
- none

## Skipped notes (4)
- 0551-standup.md: Routine standup and job runs. Nothing lasting; the query-owner tag rule is already in the ledger.
- 0552-one-off.md: One-off balance-6,000 list explicitly does not change the priority rule. Euro, SHIP-as-express and calendar-year items are already recorded or have no decision. Job runs only.
- 0554-question.md: Region basis and top-10 ranking are already recorded. AOV definition lives in metrics.md, which is not in this ledger. One-off balance-6,500 list does not change the priority rule.
- 0555-planning.md: Nightly 2 AM move is still under discussion (proposal.nightly_job_time stays as is). SHIP-as-express has no decision. Data dictionary idea and backlog items are not business rules.
