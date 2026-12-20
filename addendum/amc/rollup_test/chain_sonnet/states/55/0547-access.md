# Access requests, 2028-02-08

Attendees: Tom, Priya.

- Priya asked for write access to the gold schema. Denied: read-only for analysts.
- Audit log review done. No unusual access this week.
- Service principal for the dashboard was rotated. Old secret disabled.
- Tom asked for read access to samples.tpch. Granted through the analysts group.
- Job cost today: about 29 DBU. Within the daily limit.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| region_rollup | SKIPPED | 13 | 6,048,379 | 4.5 |
| revenue_daily | OK | 37 | 5,751,138 | 4.9 |
| returns_check | SKIPPED | 33 | 7,196,722 | 8.2 |
| late_lines_report | OK | 6 | 6,092,748 | 2.4 |
| dashboard_refresh | RETRY OK | 2 | 5,645,998 | 4.8 |
| dq_checks | RETRY OK | 27 | 5,708,910 | 5.6 |
