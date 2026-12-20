# Access requests, 2027-03-04

Attendees: Sofia, Dana.

- Dana asked for write access to the gold schema. Denied: read-only for analysts.
- Audit log review done. No unusual access this week.
- Sofia asked for read access to samples.tpch. Granted through the analysts group.
- Service principal for the dashboard was rotated. Old secret disabled.
- Job cost today: about 25 DBU. Within the daily limit.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| region_rollup | OK | 28 | 7,868,179 | 9.5 |
| returns_check | RETRY OK | 2 | 8,673,053 | 2.7 |
| customer_sync | OK | 6 | 4,004,128 | 2.0 |
| orders_extract | OK | 7 | 2,700,819 | 5.0 |
| late_lines_report | OK | 30 | 2,538,649 | 9.2 |
| dq_checks | OK | 31 | 5,219,525 | 6.1 |
