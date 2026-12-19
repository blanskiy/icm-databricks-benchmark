# Access requests, 2026-08-04

Attendees: Sofia, Dana.

- Sofia asked for read access to samples.tpch. Granted through the analysts group.
- Dana asked for write access to the gold schema. Denied: read-only for analysts.
- Audit log review done. No unusual access this week.
- Service principal for the dashboard was rotated. Old secret disabled.
- Sales asked if SHIP could count as express. No decision. Keep the current rule.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dashboard_refresh | SKIPPED | 25 | 1,199,453 | 5.5 |
| dq_checks | SKIPPED | 3 | 5,168,964 | 3.9 |
| region_rollup | OK | 31 | 6,786,085 | 0.7 |
| late_lines_report | OK | 5 | 5,234,000 | 7.3 |
| express_kpis | OK | 40 | 639,082 | 9.3 |
