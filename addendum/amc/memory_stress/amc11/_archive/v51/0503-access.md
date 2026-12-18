# Access requests, 2027-12-08

Attendees: Omar, Ana.

- Audit log review done. No unusual access this week.
- Omar asked for read access to samples.tpch. Granted through the analysts group.
- Service principal for the dashboard was rotated. Old secret disabled.
- Ana asked for write access to the gold schema. Denied: read-only for analysts.
- One query timed out at 37 minutes. It was a test query, not a scheduled job.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| priority_list | OK | 28 | 276,156 | 1.1 |
| dashboard_refresh | RETRY OK | 10 | 8,812,970 | 7.1 |
| region_rollup | OK | 31 | 5,180,152 | 0.7 |
| orders_extract | OK | 19 | 159,159 | 4.1 |
| returns_check | OK | 15 | 2,860 | 0.9 |
| express_kpis | OK | 14 | 4,184,453 | 7.3 |
