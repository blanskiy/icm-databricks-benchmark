# Run log, 2026-07-15

Attendees: Sofia, Ana.

- Job cost today: about 25 DBU. Within the daily limit.
- Row counts match the source for lineitem, orders and customer.
- One query timed out at 48 minutes. It was a test query, not a scheduled job.
- The warehouse auto-stopped after 48 minutes idle, as configured.
- The demo for the sales team moved to next Tuesday.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| region_rollup | OK | 25 | 7,432,158 | 1.0 |
| dashboard_refresh | SKIPPED | 22 | 1,856,203 | 1.1 |
| dq_checks | SKIPPED | 23 | 1,443,061 | 8.0 |
| revenue_daily | RETRY OK | 39 | 6,344,054 | 6.0 |
| customer_sync | SKIPPED | 14 | 5,820,406 | 8.3 |
| orders_extract | OK | 16 | 8,942,545 | 8.5 |
| late_lines_report | SKIPPED | 4 | 2,334,218 | 1.4 |
