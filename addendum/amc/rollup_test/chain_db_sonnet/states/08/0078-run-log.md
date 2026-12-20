# Run log, 2026-04-22

Attendees: Raj, Dana.

- Row counts match the source for lineitem, orders and customer.
- One query timed out at 36 minutes. It was a test query, not a scheduled job.
- Data quality check passed: no null ship dates, no negative prices.
- Job cost today: about 24 DBU. Within the daily limit.
- Raj is working on the regional dashboard layout.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dq_checks | SKIPPED | 3 | 5,974,799 | 2.2 |
| express_kpis | RETRY OK | 22 | 1,121,121 | 3.5 |
| dashboard_refresh | OK | 16 | 4,932,589 | 5.4 |
| customer_sync | OK | 19 | 6,165,518 | 6.1 |
