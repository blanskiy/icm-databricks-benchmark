# Access requests, 2026-01-08

Attendees: Priya, Raj.

- Priya asked for read access to samples.tpch. Granted through the analysts group.
- Raj asked for write access to the gold schema. Denied: read-only for analysts.
- Audit log review done. No unusual access this week.
- Service principal for the dashboard was rotated. Old secret disabled.
- Raj is out on Friday. Priya covers the morning checks.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| express_kpis | OK | 15 | 5,206,063 | 8.1 |
| dq_checks | SKIPPED | 39 | 8,010,614 | 1.0 |
| customer_sync | RETRY OK | 28 | 1,596,447 | 0.4 |
| region_rollup | OK | 37 | 3,408,510 | 9.2 |
