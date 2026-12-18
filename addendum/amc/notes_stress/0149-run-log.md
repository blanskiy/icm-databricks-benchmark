# Run log, 2026-07-30

Attendees: Lee, Priya.

- One query timed out at 23 minutes. It was a test query, not a scheduled job.
- The warehouse auto-stopped after 23 minutes idle, as configured.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- Row counts match the source for lineitem, orders and customer.
- Q from Lee: why do two dashboards differ? One used ship date, one order date. Explained.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| express_kpis | OK | 16 | 1,514,193 | 6.2 |
| customer_sync | SKIPPED | 28 | 3,486,986 | 6.9 |
| priority_list | OK | 23 | 480,783 | 7.7 |
| dashboard_refresh | OK | 8 | 6,039,992 | 1.8 |
| dq_checks | OK | 15 | 6,892,562 | 5.1 |
| returns_check | OK | 29 | 1,029,207 | 1.1 |
| orders_extract | OK | 32 | 767,098 | 4.7 |
