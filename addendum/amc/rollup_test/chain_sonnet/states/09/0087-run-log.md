# Run log, 2026-05-05

Attendees: Raj, Lee.

- The warehouse auto-stopped after 18 minutes idle, as configured.
- Job cost today: about 24 DBU. Within the daily limit.
- One query timed out at 18 minutes. It was a test query, not a scheduled job.
- Row counts match the source for lineitem, orders and customer.
- Regional team asked whether Egypt belongs to MIDDLE EAST or AFRICA. We follow the nation table as it is.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| express_kpis | RETRY OK | 30 | 795,214 | 5.6 |
| dashboard_refresh | RETRY OK | 31 | 3,182,207 | 5.4 |
| customer_sync | RETRY OK | 36 | 2,695,832 | 2.7 |
| orders_extract | SKIPPED | 40 | 7,269,619 | 3.1 |
| revenue_daily | OK | 31 | 3,040,867 | 4.0 |
| priority_list | RETRY OK | 18 | 6,312,509 | 9.4 |
| region_rollup | OK | 10 | 1,236,195 | 5.6 |
