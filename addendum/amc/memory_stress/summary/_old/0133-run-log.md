# Run log, 2026-07-08

Attendees: Ken, Sofia.

- One query timed out at 37 minutes. It was a test query, not a scheduled job.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- Job cost today: about 22 DBU. Within the daily limit.
- Row counts match the source for lineitem, orders and customer.
- Data quality check passed: no null ship dates, no negative prices.
- Sales asked if SHIP could count as express. No decision. Keep the current rule.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| customer_sync | OK | 8 | 6,855,086 | 3.8 |
| returns_check | RETRY OK | 1 | 5,973,725 | 1.6 |
| priority_list | SKIPPED | 7 | 7,901,802 | 7.2 |
| late_lines_report | OK | 8 | 4,949,755 | 9.1 |
