# Access requests, 2026-08-13

Attendees: Dana, Ken.

- Service principal for the dashboard was rotated. Old secret disabled.
- Dana asked for read access to samples.tpch. Granted through the analysts group.
- Ken asked for write access to the gold schema. Denied: read-only for analysts.
- Idea: add a data dictionary page. Dana will draft it.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dashboard_refresh | OK | 6 | 1,365,668 | 8.7 |
| customer_sync | OK | 36 | 6,847,204 | 4.4 |
| dq_checks | SKIPPED | 26 | 2,590,217 | 2.8 |
| returns_check | RETRY OK | 8 | 723,070 | 3.4 |
