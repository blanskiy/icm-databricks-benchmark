# Access requests, 2027-04-16

Attendees: Lee, Dana.

- Service principal for the dashboard was rotated. Old secret disabled.
- Dana asked for write access to the gold schema. Denied: read-only for analysts.
- Lee asked for read access to samples.tpch. Granted through the analysts group.
- Audit log review done. No unusual access this week.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dashboard_refresh | RETRY OK | 11 | 3,545,502 | 5.8 |
| revenue_daily | OK | 29 | 3,720,137 | 9.1 |
| late_lines_report | SKIPPED | 29 | 1,425,982 | 8.9 |
| orders_extract | OK | 14 | 3,888,645 | 5.0 |
| customer_sync | OK | 16 | 5,844,350 | 2.9 |
| dq_checks | RETRY OK | 1 | 3,253,123 | 2.8 |
| express_kpis | OK | 28 | 7,568,621 | 3.5 |
