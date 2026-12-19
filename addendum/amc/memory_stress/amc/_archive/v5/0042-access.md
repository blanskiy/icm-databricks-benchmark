# Access requests, 2026-03-03

Attendees: Ana, Ken.

- Ana asked for read access to samples.tpch. Granted through the analysts group.
- Ken asked for write access to the gold schema. Denied: read-only for analysts.
- Service principal for the dashboard was rotated. Old secret disabled.
- Nightly revenue job ran in 42 minutes. 480991 rows written. No errors.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| customer_sync | OK | 36 | 6,272,545 | 9.0 |
| priority_list | RETRY OK | 32 | 8,124,653 | 8.1 |
| late_lines_report | OK | 21 | 638,129 | 7.9 |
| dashboard_refresh | OK | 18 | 1,236,273 | 6.8 |
