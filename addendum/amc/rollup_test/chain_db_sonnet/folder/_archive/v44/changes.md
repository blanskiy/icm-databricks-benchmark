# Changes in checkpoint v44

Risk: **review**

Rolls up 10 notes, through 0440. 10 ops. Topics touched: late_lines. checkpoint.md is about 1391 of 2000 tokens.

## New topics (0)
- none

## Added (0)
- none

## Updated (1)
- late_lines/late_line_def: was 'Late line: received MORE than 2 days after the commit date. l_receiptdate > DATE_ADD(l_commitdate, 2). On-time rate follows the same rule.' [F0032], now 'Late line: received MORE than 3 days after the commit date. l_receiptdate > DATE_ADD(l_commitdate, 3). On-time rate follows the same rule.' [F0055]. Why: Ops decided the late grace period is now 3 days (was 2). (0440-ops-late-grace-3.md)

## Dropped (0)
- none

## Skipped notes (9)
- 0431-standup.md: Routine standup and job runs, no lasting rule.
- 0432-standup.md: Routine standup. Ken's read access to samples.tpch is already in the ledger.
- 0433-planning.md: Nightly job move to 2 AM is still only under discussion. The existing proposal key already covers it, so nothing changes.
- 0434-run-log.md: Routine run log. Mia's gold schema write denial is already in the ledger.
- 0435-question.md: User Q&A restating existing rules, nothing new.
- 0436-question.md: User Q&A restating existing rules, nothing new.
- 0437-one-off.md: One-off requests and non-decisions. Ana's read access is already in the ledger. No rule changes.
- 0438-one-off.md: One-off requests and non-decisions, no rule change.
- 0439-question.md: User Q&A restating existing rules, nothing new.
