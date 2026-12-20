# Run log, 2026-01-22

Attendees: Lee, Priya.

- Row counts match the source for lineitem, orders and customer.
- Nightly revenue job ran in 13 minutes. 5382785 rows written. No errors.
- Job cost today: about 9 DBU. Within the daily limit.
- One query timed out at 13 minutes. It was a test query, not a scheduled job.
- The warehouse auto-stopped after 13 minutes idle, as configured.
- Sales asked if SHIP could count as express. No decision. Keep the current rule.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| orders_extract | SKIPPED | 33 | 7,969,969 | 5.0 |
| priority_list | SKIPPED | 8 | 1,022,117 | 6.3 |
| revenue_daily | SKIPPED | 26 | 2,872,177 | 2.9 |
| dq_checks | RETRY OK | 22 | 7,451,755 | 1.6 |
| region_rollup | OK | 25 | 8,183,468 | 4.5 |
| late_lines_report | SKIPPED | 18 | 6,174,432 | 8.0 |
| customer_sync | SKIPPED | 28 | 7,765,010 | 1.1 |
