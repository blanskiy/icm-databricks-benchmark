# Access requests, 2026-04-07

Attendees: Sofia, Omar.

- Service principal for the dashboard was rotated. Old secret disabled.
- Audit log review done. No unusual access this week.
- Sofia asked for read access to samples.tpch. Granted through the analysts group.
- Omar asked for write access to the gold schema. Denied: read-only for analysts.
- Idea: add a data dictionary page. Sofia will draft it.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dashboard_refresh | RETRY OK | 16 | 6,977,911 | 0.7 |
| orders_extract | RETRY OK | 2 | 2,310,372 | 8.0 |
| express_kpis | OK | 19 | 885,721 | 9.5 |
| dq_checks | SKIPPED | 32 | 5,734,004 | 8.9 |
| late_lines_report | OK | 39 | 2,100,233 | 5.4 |
