# Changes in checkpoint v44

Risk: **review**

Rolls up 10 notes, through 0440. 10 ops. Topics touched: late_lines. checkpoint.md is about 1318 of 2000 tokens.

## New topics (0)
- none

## Added (0)
- none

## Updated (1)
- late_lines/late_line_rule: was 'Late line: received MORE than 2 days after the commit date. SQL: l_receiptdate > DATE_ADD(l_commitdate, 2). On-time rate follows the same rule.' [F0033], now 'Late line: received MORE than 3 days after the commit date (grace period is 3 days, was 2). SQL: l_receiptdate > DATE_ADD(l_commitdate, 3). On-time rate follows the same rule.' [F0084]. Why: Note 0440 decided the late grace period is now 3 days. (0440-ops-late-grace-3.md)

## Dropped (0)
- none

## Skipped notes (9)
- 0431-standup.md: Routine standup and job runs, nothing lasting.
- 0432-standup.md: Routine standup. Ken's samples.tpch access is already in the ledger as an analysts-group read grant, so a repeat grant adds no new rule.
- 0433-planning.md: Backlog and job runs. The 2 AM job move is only an idea with no decision.
- 0434-run-log.md: Routine run log. Mia's write denial on the gold schema is already covered by the ledger rule that write requests are always denied.
- 0435-question.md: User Q&A that restates existing rules. No new decision.
- 0436-question.md: User Q&A with no rule change.
- 0437-one-off.md: One-off requests and no-decision items. All existing rules are unchanged. Ana's samples.tpch access is already in the ledger.
- 0438-one-off.md: One-off requests and no-decision items. No rule change.
- 0439-question.md: User Q&A that restates existing rules.
