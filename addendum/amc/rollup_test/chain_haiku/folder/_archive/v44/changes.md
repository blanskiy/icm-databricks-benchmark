# Changes in checkpoint v44

Risk: **review**

Rolls up 10 notes, through 0440. 9 ops. Topics touched: late_lines, team_ops. checkpoint.md is about 1759 of 2000 tokens.

## New topics (0)
- none

## Added (0)
- none

## Updated (2)
- late_lines/late_definition: was 'Late line = l_receiptdate > DATE_ADD(l_commitdate, 2), i.e. received MORE than 2 days after commit date (SQL: l_receiptdate > DATE_ADD(l_commitdate, 2)). On-time rate follows the same rule. Decided 2026-07-31.' [F0034], now 'Late line = l_receiptdate > DATE_ADD(l_commitdate, 3), i.e. received MORE than 3 days after commit date (SQL: l_receiptdate > DATE_ADD(l_commitdate, 3)). On-time rate follows the same rule. Decided 2027-09-10 by Ken and Raj; grace period is now 3 days (was 2).' [F0069]. Why: Ops decision on 2027-09-10 changes the late grace period from 2 days to 3 days. (0440-ops-late-grace-3.md)
- team_ops/access.samples_tpch: was 'Read access to samples.tpch is granted through the analysts group (Ana, Priya, Sofia, Dana, Lee, Omar, Ken, Mia, Tom, Raj). Grants: Raj 2026-07-01; Lee 2027-01-19; Priya 2027-01-27; Sofia 2027-02-01 (re-granted 2027-03-04); Ken 2027-03-01 and 2027-04-01; Tom 2027-03-29; Dana 2027-04-12; Lee 2027-04-16; Ken 2027-04-23; Priya 2027-04-26; Mia 2027-04-28; Tom 2027-05-03; Priya 2027-05-31; Mia 2027-06-04; Sofia 2027-06-21; Lee 2027-06-24; Ana 2027-06-29; Ana 2027-06-30; Omar 2027-07-02; Omar 2027-07-12; Lee 2027-07-13; Sofia 2027-07-15; Tom 2027-08-11; Omar 2027-08-16; Ana 2027-08-18; Ken 2027-08-27.' [F0068], now 'Read access to samples.tpch is granted through the analysts group (Ana, Priya, Sofia, Dana, Lee, Omar, Ken, Mia, Tom, Raj). Grants: Raj 2026-07-01; Lee 2027-01-19; Priya 2027-01-27; Sofia 2027-02-01 (re-granted 2027-03-04); Ken 2027-03-01 and 2027-04-01; Tom 2027-03-29; Dana 2027-04-12; Lee 2027-04-16; Ken 2027-04-23; Priya 2027-04-26; Mia 2027-04-28; Tom 2027-05-03; Priya 2027-05-31; Mia 2027-06-04; Sofia 2027-06-21; Lee 2027-06-24; Ana 2027-06-29; Ana 2027-06-30; Omar 2027-07-02; Omar 2027-07-12; Lee 2027-07-13; Sofia 2027-07-15; Tom 2027-08-11; Omar 2027-08-16; Ana 2027-08-18; Ken 2027-08-27; Ken 2027-08-31; Ana 2027-09-07.' [F0070]. Why: Two new read-access grants for samples.tpch: Ken (2027-08-31, via analysts group) and Ana (2027-09-07, via analysts group). (0432-standup.md, 0437-one-off.md)

## Dropped (0)
- none

## Skipped notes (7)
- 0431-standup.md: Standup logistics and job run stats only; no business rule or lasting fact.
- 0433-planning.md: Nightly job move to 2 AM is still under discussion; proposal.nightly_job_time stays as is. Other items are backlog and job stats.
- 0434-run-log.md: Run log and job stats. Mia's gold-schema write request was denied; access.gold_schema already records read-only status.
- 0435-question.md: Restates existing rules (gross margin follows net revenue, region is customer-based, top-N ties by key). Already in ledger; no change.
- 0436-question.md: Repeats existing answers (ship vs order date, AOV definition, top 10 nations). No new rule.
- 0438-one-off.md: SHIP-as-express still undecided (keep current rule); 3-decimal audit report is one-off; 9000 list does not change priority rule; Egypt follows nation table; calendar-vs-fiscal slide fix needs no rule change. All already recorded.
- 0439-question.md: Repeats existing answers (top 10 nations, customer-based region, ship vs order date). No new rule.
