# Access requests, 2027-01-08

Attendees: Dana, Sofia.

- Audit log review done. No unusual access this week.
- Sofia asked for write access to the gold schema. Denied: read-only for analysts.
- Dana asked for read access to samples.tpch. Granted through the analysts group.
- Service principal for the dashboard was rotated. Old secret disabled.
- One query timed out at 23 minutes. It was a test query, not a scheduled job.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| late_lines_report | OK | 37 | 3,017,740 | 7.1 |
| priority_list | RETRY OK | 35 | 4,978,864 | 9.5 |
| revenue_daily | RETRY OK | 35 | 6,869,881 | 7.7 |
| orders_extract | OK | 18 | 3,616,710 | 0.4 |
| dashboard_refresh | SKIPPED | 30 | 6,210,957 | 8.7 |
| customer_sync | SKIPPED | 26 | 1,645,511 | 2.4 |
| dq_checks | SKIPPED | 7 | 5,029,699 | 7.2 |
