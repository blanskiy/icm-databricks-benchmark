# Access requests, 2026-07-30

Attendees: Dana, Priya.

- Audit log review done. No unusual access this week.
- Priya asked for write access to the gold schema. Denied: read-only for analysts.
- Service principal for the dashboard was rotated. Old secret disabled.
- Finance asked for a one-time report with 3 decimals for an audit sample. The normal rounding rule does not change.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| express_kpis | OK | 8 | 81,069 | 8.0 |
| customer_sync | OK | 9 | 6,382,049 | 5.4 |
| revenue_daily | OK | 28 | 5,551,888 | 1.8 |
| dq_checks | RETRY OK | 5 | 7,354,090 | 3.1 |
| region_rollup | OK | 27 | 3,411,405 | 7.1 |
| orders_extract | OK | 17 | 8,328,888 | 0.3 |
| dashboard_refresh | SKIPPED | 29 | 3,151,019 | 1.2 |
