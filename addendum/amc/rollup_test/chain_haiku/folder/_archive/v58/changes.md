# Changes in checkpoint v58

Risk: **review**

Rolls up 10 notes, through 0580. 11 ops. Topics touched: team_ops. checkpoint.md is about 1613 of 2000 tokens.

## New topics (0)
- none

## Added (0)
- none

## Updated (3)
- team_ops/access.gold_schema: was 'Analysts are read-only on the gold schema. Write requests denied (Raj 2028-01-17, Sofia 2028-01-21, Ana 2028-02-16, Ana 2028-02-22, Sofia 2028-02-23, Ana 2028-02-24).' [F0103], now 'Analysts are read-only on the gold schema. Write requests denied (Raj 2028-01-17, Sofia 2028-01-21, Ana 2028-02-16, Ana 2028-02-22, Sofia 2028-02-23, Ana 2028-02-24, Sofia 2028-03-13, Raj 2028-03-22).' [F0107]. Why: Sofia's write request on 2028-03-13 and Raj's on 2028-03-22 were both denied; read-only rule unchanged. (0571-access.md, 0578-access.md)
- team_ops/access.samples_tpch: was 'Read access to samples.tpch is granted through the analysts group (Ana, Priya, Sofia, Dana, Lee, Omar, Ken, Mia, Tom, Raj). Latest grants: Tom 2028-03-10; Dana 2028-03-08; Tom 2028-03-07; Raj 2028-03-03; Omar 2028-03-02; Sofia 2028-02-24; Ana 2028-02-23; Mia 2028-01-17; Ken 2028-01-12; Priya 2027-12-22. Older grant log dropped (not needed for SQL answers).' [F0106], now 'Read access to samples.tpch is granted through the analysts group (Ana, Priya, Sofia, Dana, Lee, Omar, Ken, Mia, Tom, Raj). Latest grants: Lee 2028-03-13; Tom 2028-03-10; Dana 2028-03-08; Tom 2028-03-07; Raj 2028-03-03; Omar 2028-03-02; Sofia 2028-02-24; Ana 2028-02-23; Mia 2028-01-17; Ken 2028-01-12; Priya 2027-12-22. Older grant log dropped (not needed for SQL answers).' [F0108]. Why: Lee was granted read access to samples.tpch through the analysts group on 2028-03-13. (0571-access.md)
- team_ops/dashboard_sp_rotation: was 'Dashboard service principal secret is rotated periodically; last rotation 2028-03-02 (previous: 2028-02-24, 2028-02-23, 2028-02-21, 2028-02-16, 2028-02-08, 2028-01-21, 2028-01-17, 2028-01-14, 2027-12-22). The old secret is disabled each time.' [F0105], now 'Dashboard service principal secret is rotated periodically; last rotation 2028-03-22 (previous: 2028-03-13, 2028-03-02, 2028-02-24, 2028-02-23, 2028-02-21, 2028-02-16, 2028-02-08, 2028-01-21, 2028-01-17, 2028-01-14, 2027-12-22). The old secret is disabled each time.' [F0109]. Why: Secret was rotated again on 2028-03-13 and 2028-03-22; the old secret was disabled each time. (0571-access.md, 0578-access.md)

## Dropped (0)
- none

## Skipped notes (8)
- 0572-run-log.md: Retries, row-count checks and a fixed calendar-vs-fiscal slide; no rule change.
- 0573-question.md: Q&A that restates existing rules (gross margin, top-N ties, customer region); no new or changed rule.
- 0574-planning.md: Nightly job move to 2 AM is still undecided (proposal.nightly_job_time stays as is); other items are planning with no dates or rules.
- 0575-sales-large-claim.md: Confirms the large_order threshold is unchanged at 250000; the 300000 figure is stale and not recorded.
- 0576-standup.md: Standup logistics; the marketing balance-over-4000 list is one-off and explicitly does not change priority_accounts.
- 0577-standup.md: Standup logistics, a laptop policy sent to IT, and a timed-out test query; nothing lasting.
- 0579-run-log.md: Auto-stop after 27 idle minutes is consistent with the configured 40-minute setting; job runs and top-10 Q&A need no ledger change.
- 0580-question.md: Q&A restating existing definitions (AOV, gross margin, top-N, customer region); job run only.
