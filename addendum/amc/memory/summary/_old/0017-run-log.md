# Run log, 2026-01-27

Attendees: Raj, Ana.

- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- One query timed out at 5 minutes. It was a test query, not a scheduled job.
- Row counts match the source for lineitem, orders and customer.
- Service principal for the dashboard was rotated. Old secret disabled.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dq_checks | OK | 25 | 7,391,330 | 0.9 |
| express_kpis | SKIPPED | 10 | 1,492,097 | 2.3 |
| customer_sync | RETRY OK | 39 | 389,061 | 3.1 |
| revenue_daily | RETRY OK | 26 | 8,711,404 | 7.9 |
| region_rollup | RETRY OK | 39 | 2,783,568 | 4.5 |
| orders_extract | OK | 28 | 6,754,438 | 5.2 |
| late_lines_report | RETRY OK | 13 | 967,302 | 3.2 |
