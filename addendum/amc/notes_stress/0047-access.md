# Access requests, 2026-03-10

Attendees: Ken, Dana.

- Dana asked for write access to the gold schema. Denied: read-only for analysts.
- Service principal for the dashboard was rotated. Old secret disabled.
- Ken asked for read access to samples.tpch. Granted through the analysts group.
- Audit log review done. No unusual access this week.
- Someone used calendar year where fiscal year was meant in a slide. Slide fixed. No rule change.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| priority_list | SKIPPED | 22 | 8,221,024 | 2.7 |
| dq_checks | SKIPPED | 17 | 4,789,646 | 2.7 |
| express_kpis | RETRY OK | 2 | 1,986,834 | 4.7 |
| late_lines_report | OK | 4 | 4,639,114 | 8.1 |
| region_rollup | OK | 29 | 2,654,754 | 1.4 |
