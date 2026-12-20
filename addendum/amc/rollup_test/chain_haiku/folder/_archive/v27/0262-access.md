# Access requests, 2027-01-05

Attendees: Tom, Lee.

- Lee asked for write access to the gold schema. Denied: read-only for analysts.
- Tom asked for read access to samples.tpch. Granted through the analysts group.
- Audit log review done. No unusual access this week.
- Service principal for the dashboard was rotated. Old secret disabled.
- Nightly revenue job ran in 34 minutes. 488077 rows written. No errors.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| region_rollup | RETRY OK | 11 | 7,665,946 | 9.2 |
| customer_sync | RETRY OK | 15 | 5,019,051 | 3.8 |
| orders_extract | OK | 3 | 3,664,076 | 4.8 |
| dashboard_refresh | OK | 10 | 132,967 | 2.3 |
| revenue_daily | OK | 12 | 3,174,599 | 7.1 |
| late_lines_report | OK | 23 | 2,032,519 | 7.0 |
