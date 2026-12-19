# Access requests, 2026-02-19

Attendees: Mia, Raj.

- Service principal for the dashboard was rotated. Old secret disabled.
- Raj asked for write access to the gold schema. Denied: read-only for analysts.
- Mia asked for read access to samples.tpch. Granted through the analysts group.
- Audit log review done. No unusual access this week.
- Reminder: tag every query in the shared folder with an owner.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| late_lines_report | RETRY OK | 13 | 7,569,225 | 7.2 |
| region_rollup | OK | 33 | 3,119,059 | 2.5 |
| priority_list | OK | 37 | 844,575 | 8.9 |
| dq_checks | OK | 32 | 5,036,773 | 4.9 |
