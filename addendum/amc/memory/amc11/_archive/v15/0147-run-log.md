# Run log, 2026-07-28

Attendees: Tom, Priya.

- Row counts match the source for lineitem, orders and customer.
- One query timed out at 12 minutes. It was a test query, not a scheduled job.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- The warehouse auto-stopped after 12 minutes idle, as configured.
- We agreed to keep standups to 15 minutes.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| priority_list | SKIPPED | 13 | 3,014,686 | 2.3 |
| dashboard_refresh | OK | 2 | 2,551,177 | 8.5 |
| returns_check | OK | 23 | 474,952 | 8.6 |
| express_kpis | OK | 23 | 4,299,607 | 8.7 |
| orders_extract | OK | 29 | 6,249,135 | 5.6 |
