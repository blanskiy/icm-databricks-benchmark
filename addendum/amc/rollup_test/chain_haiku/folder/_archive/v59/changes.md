# Changes in checkpoint v59

Risk: **review**

Rolls up 10 notes, through 0590. 11 ops. Topics touched: late_lines, team_ops. checkpoint.md is about 1621 of 2000 tokens.

## New topics (0)
- none

## Added (0)
- none

## Updated (3)
- team_ops/access.gold_schema: was 'Analysts are read-only on the gold schema. Write requests denied (Raj 2028-01-17, Sofia 2028-01-21, Ana 2028-02-16, Ana 2028-02-22, Sofia 2028-02-23, Ana 2028-02-24, Sofia 2028-03-13, Raj 2028-03-22).' [F0107], now 'Analysts are read-only on the gold schema. Write requests denied (Raj 2028-01-17, Sofia 2028-01-21, Ana 2028-02-16, Ana 2028-02-22, Sofia 2028-02-23, Ana 2028-02-24, Sofia 2028-03-13, Raj 2028-03-22, Priya 2028-04-05).' [F0110]. Why: Priya asked for gold schema write access on 2028-04-05; denied under the read-only rule. (0588-access.md)
- team_ops/access.samples_tpch: was 'Read access to samples.tpch is granted through the analysts group (Ana, Priya, Sofia, Dana, Lee, Omar, Ken, Mia, Tom, Raj). Latest grants: Lee 2028-03-13; Tom 2028-03-10; Dana 2028-03-08; Tom 2028-03-07; Raj 2028-03-03; Omar 2028-03-02; Sofia 2028-02-24; Ana 2028-02-23; Mia 2028-01-17; Ken 2028-01-12; Priya 2027-12-22. Older grant log dropped (not needed for SQL answers).' [F0108], now 'Read access to samples.tpch is granted through the analysts group (Ana, Priya, Sofia, Dana, Lee, Omar, Ken, Mia, Tom, Raj). Latest grants: Ana 2028-04-05; Lee 2028-03-13; Tom 2028-03-10; Dana 2028-03-08; Tom 2028-03-07; Raj 2028-03-03; Omar 2028-03-02; Sofia 2028-02-24; Ana 2028-02-23; Mia 2028-01-17; Ken 2028-01-12; Priya 2027-12-22. Older grant log dropped (not needed for SQL answers).' [F0111]. Why: Ana was granted read access to samples.tpch through the analysts group on 2028-04-05. (0588-access.md)
- late_lines/late_definition: was 'Late line = l_receiptdate > DATE_ADD(l_commitdate, 3), i.e. received MORE than 3 days after commit date (SQL: l_receiptdate > DATE_ADD(l_commitdate, 3)). On-time rate follows the same rule. Decided 2027-09-10 by Ken and Raj; grace period is now 3 days (was 2).' [F0069], now 'Late line = l_receiptdate > DATE_ADD(l_commitdate, 1), i.e. received MORE than 1 day after commit date (SQL: l_receiptdate > DATE_ADD(l_commitdate, 1)). On-time rate follows the same rule. Decided 2028-04-07 by Ken and Raj; grace period is now 1 day (was 3).' [F0112]. Why: Ken and Raj decided on 2028-04-07 that the late grace period is now 1 day, replacing the 3-day grace. (0590-ops-late-grace-1.md)

## Dropped (0)
- none

## Skipped notes (8)
- 0581-question.md: Q&A and job runs. Date basis, customer region, top-10 ordering and the 2 AM nightly job proposal are already recorded; no new rule.
- 0582-planning.md: Planning and job runs. Nightly job move is still an undecided proposal (proposal.nightly_job_time); the orders retry was a network blip.
- 0583-one-off.md: One-off requests. 3-decimal audit report, no currency conversion, one-off balance list, calendar-vs-fiscal slide fix and Egypt mapping change no lasting rule; all already recorded.
- 0584-standup.md: Standup and job runs. Customer-based region rule already recorded; the rest is not a business rule.
- 0585-one-off.md: One-off requests and job runs. Nothing new: priority rule unchanged, Egypt, euros, 3-decimal audit and gross margin basis already recorded.
- 0586-standup.md: Standup and job runs. Demo, pairing and coverage notes only.
- 0587-planning.md: Planning and job runs. Nightly job proposal still undecided; alerting review and data dictionary idea are not rules.
- 0589-question.md: Q&A and job runs. Top-10 ordering, currency, and gross margin basis already recorded. AOV definition lives in metrics.md, not in this note.
