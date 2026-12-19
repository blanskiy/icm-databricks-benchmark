# Run log, 2026-01-29

Attendees: Ana, Priya.

- The warehouse auto-stopped after 32 minutes idle, as configured.
- Nightly revenue job ran in 32 minutes. 5042649 rows written. No errors.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- One query timed out at 32 minutes. It was a test query, not a scheduled job.
- Row counts match the source for lineitem, orders and customer.
- Regional team asked whether Egypt belongs to MIDDLE EAST or AFRICA. We follow the nation table as it is.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dashboard_refresh | SKIPPED | 10 | 2,756,573 | 8.7 |
| orders_extract | RETRY OK | 28 | 7,958,638 | 6.3 |
| express_kpis | OK | 6 | 3,326,862 | 4.4 |
| late_lines_report | RETRY OK | 16 | 7,108,924 | 8.2 |
| customer_sync | OK | 8 | 7,602,017 | 2.7 |
