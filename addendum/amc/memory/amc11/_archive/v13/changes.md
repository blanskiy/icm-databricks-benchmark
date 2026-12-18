# Changes in checkpoint v13

Risk: **low**

Rolls up 10 notes, through 0130. 10 ops. Topics touched: late_lines. checkpoint.md is about 842 of 3000 tokens.

## New topics (0)
- none

## Added (1)
- F0014 late_lines/definition: A line is late only if it is received MORE than 2 days after the commit date. SQL: l_receiptdate > DATE_ADD(l_commitdate, 2). Before 2026-06-26, any day after commit counted as late. The on-time rate follows the same rule: on-time = NOT late under this definition. (0125-ops-late-grace.md)

## Updated (0)
- none

## Dropped (0)
- none

## Skipped notes (9)
- 0121-standup.md: Routine standup and job runs; nothing lasting.
- 0122-one-off.md: One-off marketing list with a 6,000 threshold does not change the priority rule. No decision on SHIP as express. Egypt follows the nation table as already recorded.
- 0123-planning.md: Ideas and backlog only, with no decisions. Gross margin already follows net revenue in the ledger.
- 0124-access.md: Access facts and the customer-region rule are already in the ledger. The rest is routine.
- 0126-one-off.md: One-off 4,000 balance list does not change the priority rule. Currency, Egypt and customer-region rules are already in the ledger.
- 0127-one-off.md: One-time 3-decimal audit report does not change the rounding rule. Currency is already in the ledger. The calendar-year slide was fixed with no rule change.
- 0128-run-log.md: Routine run log. The gold schema write denial is already in the ledger.
- 0129-standup.md: Routine standup. The one-off 6,000 marketing list does not change the priority rule.
- 0130-access.md: Routine access requests and job runs. Access facts are already in the ledger.
