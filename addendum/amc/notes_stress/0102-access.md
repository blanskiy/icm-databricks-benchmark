# Access requests, 2026-05-26

Attendees: Ana, Tom.

- Audit log review done. No unusual access this week.
- Ana asked for read access to samples.tpch. Granted through the analysts group.
- Tom asked for write access to the gold schema. Denied: read-only for analysts.
- Service principal for the dashboard was rotated. Old secret disabled.
- The warehouse auto-stopped after 42 minutes idle, as configured.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dq_checks | OK | 12 | 7,513,045 | 8.5 |
| region_rollup | RETRY OK | 21 | 7,193,751 | 8.0 |
| customer_sync | OK | 13 | 8,589,876 | 5.1 |
| returns_check | SKIPPED | 23 | 1,047,374 | 4.8 |
