# Access requests, 2028-01-12

Attendees: Ken, Priya.

- Ken asked for read access to samples.tpch. Granted through the analysts group.
- Priya asked for write access to the gold schema. Denied: read-only for analysts.
- Audit log review done. No unusual access this week.
- Service principal for the dashboard was rotated. Old secret disabled.
- We will review the alerting thresholds next month.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| late_lines_report | OK | 29 | 2,172,474 | 1.8 |
| dq_checks | RETRY OK | 39 | 5,810,693 | 3.5 |
| customer_sync | OK | 30 | 8,875,912 | 1.4 |
| express_kpis | RETRY OK | 17 | 6,956,745 | 9.0 |
| orders_extract | SKIPPED | 21 | 4,796,218 | 3.1 |
| dashboard_refresh | OK | 5 | 4,223,200 | 1.5 |
