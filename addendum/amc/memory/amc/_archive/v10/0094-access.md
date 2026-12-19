# Access requests, 2026-05-14

Attendees: Tom, Dana.

- Service principal for the dashboard was rotated. Old secret disabled.
- Tom asked for read access to samples.tpch. Granted through the analysts group.
- Audit log review done. No unusual access this week.
- Dana asked for write access to the gold schema. Denied: read-only for analysts.
- We agreed to keep standups to 15 minutes.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| revenue_daily | SKIPPED | 37 | 6,284,370 | 3.3 |
| late_lines_report | OK | 31 | 2,088,954 | 4.0 |
| customer_sync | OK | 3 | 3,897,146 | 4.9 |
| returns_check | OK | 38 | 3,464,819 | 6.8 |
| dq_checks | RETRY OK | 39 | 3,096,858 | 0.4 |
| orders_extract | OK | 34 | 3,779,570 | 3.3 |
