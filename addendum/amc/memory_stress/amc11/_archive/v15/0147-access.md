# Access requests, 2026-07-28

Attendees: Lee, Priya.

- Service principal for the dashboard was rotated. Old secret disabled.
- Audit log review done. No unusual access this week.
- Priya asked for write access to the gold schema. Denied: read-only for analysts.
- Lee asked for read access to samples.tpch. Granted through the analysts group.
- Priya is out on Friday. Lee covers the morning checks.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| region_rollup | OK | 34 | 3,502,658 | 8.5 |
| dashboard_refresh | OK | 15 | 7,683,664 | 5.4 |
| orders_extract | OK | 8 | 6,562,776 | 6.7 |
| customer_sync | RETRY OK | 36 | 2,990,915 | 8.1 |
| returns_check | RETRY OK | 30 | 7,356,831 | 4.3 |
