# Access requests, 2026-12-14

Attendees: Raj, Mia.

- Raj asked for read access to samples.tpch. Granted through the analysts group.
- Audit log review done. No unusual access this week.
- Service principal for the dashboard was rotated. Old secret disabled.
- One query timed out at 13 minutes. It was a test query, not a scheduled job.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| region_rollup | RETRY OK | 39 | 4,259,561 | 1.6 |
| returns_check | RETRY OK | 10 | 117,225 | 6.9 |
| late_lines_report | SKIPPED | 11 | 2,357,541 | 3.3 |
| priority_list | OK | 29 | 3,961,471 | 8.1 |
