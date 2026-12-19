# Run log, 2026-01-16

Attendees: Mia, Omar.

- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- Job cost today: about 8 DBU. Within the daily limit.
- Row counts match the source for lineitem, orders and customer.
- The demo for the sales team moved to next Tuesday.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| orders_extract | SKIPPED | 5 | 1,037,135 | 7.7 |
| late_lines_report | SKIPPED | 1 | 7,273,108 | 6.4 |
| dashboard_refresh | OK | 25 | 1,236,727 | 5.8 |
| revenue_daily | OK | 1 | 5,937,349 | 2.4 |
| region_rollup | OK | 6 | 4,929,005 | 0.9 |
| dq_checks | RETRY OK | 20 | 2,733,198 | 5.3 |
| returns_check | OK | 17 | 7,147,464 | 1.0 |
