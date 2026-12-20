# Access requests, 2026-04-16

Attendees: Ana, Omar.

- Audit log review done. No unusual access this week.
- Omar asked for write access to the gold schema. Denied: read-only for analysts.
- Ana asked for read access to samples.tpch. Granted through the analysts group.
- Service principal for the dashboard was rotated. Old secret disabled.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| revenue_daily | OK | 3 | 1,296,306 | 9.2 |
| dashboard_refresh | OK | 11 | 951,813 | 1.5 |
| express_kpis | OK | 28 | 4,654,577 | 4.3 |
| returns_check | OK | 35 | 3,473,661 | 6.2 |
| late_lines_report | SKIPPED | 7 | 5,433,067 | 0.6 |
| dq_checks | SKIPPED | 16 | 1,638,993 | 4.9 |
