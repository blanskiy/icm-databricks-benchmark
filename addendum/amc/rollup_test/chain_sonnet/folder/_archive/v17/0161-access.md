# Access requests, 2026-08-17

Attendees: Lee, Tom.

- Audit log review done. No unusual access this week.
- Tom asked for write access to the gold schema. Denied: read-only for analysts.
- Service principal for the dashboard was rotated. Old secret disabled.
- Lee asked for read access to samples.tpch. Granted through the analysts group.
- Tom is out on Friday. Lee covers the morning checks.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| orders_extract | RETRY OK | 36 | 931,724 | 5.7 |
| returns_check | OK | 1 | 5,055,221 | 4.7 |
| priority_list | RETRY OK | 14 | 3,854,946 | 2.3 |
| express_kpis | OK | 39 | 5,878,624 | 4.2 |
| dq_checks | RETRY OK | 28 | 4,288,671 | 0.8 |
| dashboard_refresh | OK | 14 | 3,520,126 | 0.4 |
