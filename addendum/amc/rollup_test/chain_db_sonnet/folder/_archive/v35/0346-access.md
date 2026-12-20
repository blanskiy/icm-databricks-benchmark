# Access requests, 2027-05-03

Attendees: Tom, Lee.

- Service principal for the dashboard was rotated. Old secret disabled.
- Audit log review done. No unusual access this week.
- Lee asked for write access to the gold schema. Denied: read-only for analysts.
- Tom asked for read access to samples.tpch. Granted through the analysts group.
- Idea: add a data dictionary page. Tom will draft it.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| orders_extract | SKIPPED | 26 | 6,399,612 | 9.1 |
| revenue_daily | OK | 9 | 8,537,734 | 4.5 |
| dashboard_refresh | RETRY OK | 11 | 5,464,419 | 2.8 |
| dq_checks | OK | 36 | 7,126,704 | 1.3 |
| priority_list | OK | 40 | 7,578,009 | 5.1 |
