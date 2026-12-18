# Run log, 2026-08-12

Attendees: Tom, Mia.

- Data quality check passed: no null ship dates, no negative prices.
- Row counts match the source for lineitem, orders and customer.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- We agreed to keep standups to 15 minutes.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dq_checks | OK | 7 | 1,926,705 | 0.3 |
| customer_sync | RETRY OK | 3 | 5,985,663 | 4.5 |
| revenue_daily | SKIPPED | 13 | 7,997,677 | 7.6 |
| late_lines_report | OK | 29 | 1,798,198 | 6.2 |
