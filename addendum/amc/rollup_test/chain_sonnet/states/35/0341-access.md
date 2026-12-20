# Access requests, 2027-04-26

Attendees: Priya, Dana.

- Priya asked for read access to samples.tpch. Granted through the analysts group.
- Audit log review done. No unusual access this week.
- Dana asked for write access to the gold schema. Denied: read-only for analysts.
- Service principal for the dashboard was rotated. Old secret disabled.
- One query timed out at 37 minutes. It was a test query, not a scheduled job.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| late_lines_report | OK | 15 | 6,700,573 | 7.6 |
| region_rollup | OK | 25 | 4,295,830 | 2.4 |
| dq_checks | OK | 31 | 2,404,176 | 5.3 |
| dashboard_refresh | OK | 16 | 1,481,751 | 1.8 |
