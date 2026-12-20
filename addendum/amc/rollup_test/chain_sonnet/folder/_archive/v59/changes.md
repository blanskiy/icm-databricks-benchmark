# Changes in checkpoint v59

Risk: **review**

Rolls up 10 notes, through 0590. 10 ops. Topics touched: late_lines. checkpoint.md is about 1117 of 2000 tokens.

## New topics (0)
- none

## Added (0)
- none

## Updated (1)
- late_lines/late_line_rule: was 'Late line: received MORE than 3 days after the commit date (grace period is 3 days, was 2). SQL: l_receiptdate > DATE_ADD(l_commitdate, 3). On-time rate follows the same rule.' [F0084], now 'Late line: received MORE than 1 day after the commit date (grace period is 1 day, was 3, 2 before that). SQL: l_receiptdate > DATE_ADD(l_commitdate, 1). On-time rate follows the same rule.' [F0098]. Why: Note 0590 decided the late grace period is now 1 day. (0590-ops-late-grace-1.md)

## Dropped (0)
- none

## Skipped notes (9)
- 0581-question.md: Routine Q&A and job runs. Region rule already in ledger (region_is_customer). The 2 AM job move is only under discussion.
- 0582-planning.md: Backlog grooming, undecided 2 AM idea, a retry cause, and job runs. Nothing lasting.
- 0583-one-off.md: One-off requests (3-decimal audit report, euros, balance over 4,000 list, calendar vs fiscal year slide, Egypt). No rule changes; existing rules already cover them.
- 0584-standup.md: Routine standup. The region question is already covered by region_is_customer.
- 0585-one-off.md: One-off requests only. No rule changes: existing rules for priority accounts, currency, rounding and fiscal year stand.
- 0586-standup.md: Routine standup, no lasting facts.
- 0587-planning.md: Planning chatter, undecided ideas, job runs. Nothing lasting.
- 0588-access.md: Priya's write request was denied and Ana's read request was granted. Both follow the existing gold_schema_access and samples_tpch_access rules, and individual dates are no longer tracked.
- 0589-question.md: Routine Q&A. Gross margin follows net revenue, already covered. Euros request follows the existing currency rule.
