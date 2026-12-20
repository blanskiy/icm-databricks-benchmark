# Access requests, 2026-07-01

Attendees: Raj, Ana.

- Ana asked for write access to the gold schema. Denied: read-only for analysts.
- Raj asked for read access to samples.tpch. Granted through the analysts group.
- Audit log review done. No unusual access this week.
- Service principal for the dashboard was rotated. Old secret disabled.
- Raj is working on the regional dashboard layout.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| returns_check | OK | 36 | 4,515,674 | 1.1 |
| dashboard_refresh | OK | 3 | 2,357,006 | 5.4 |
| dq_checks | OK | 38 | 4,266,262 | 8.6 |
| late_lines_report | SKIPPED | 16 | 2,080,197 | 6.4 |
| express_kpis | SKIPPED | 25 | 8,059,796 | 1.0 |
