# Access requests, 2026-04-30

Attendees: Tom, Mia.

- Audit log review done. No unusual access this week.
- Mia asked for write access to the gold schema. Denied: read-only for analysts.
- Tom asked for read access to samples.tpch. Granted through the analysts group.
- Service principal for the dashboard was rotated. Old secret disabled.
- Job cost today: about 17 DBU. Within the daily limit.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dashboard_refresh | OK | 37 | 3,824,094 | 7.3 |
| returns_check | RETRY OK | 39 | 5,810,139 | 2.2 |
| dq_checks | SKIPPED | 23 | 1,728,413 | 8.6 |
| orders_extract | SKIPPED | 10 | 7,093,966 | 2.2 |
| region_rollup | RETRY OK | 31 | 4,639,533 | 2.4 |
| late_lines_report | OK | 10 | 6,991,356 | 2.5 |
