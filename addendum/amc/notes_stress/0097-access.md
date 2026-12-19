# Access requests, 2026-05-19

Attendees: Mia, Ken.

- Service principal for the dashboard was rotated. Old secret disabled.
- Ken asked for write access to the gold schema. Denied: read-only for analysts.
- Mia asked for read access to samples.tpch. Granted through the analysts group.
- Next quarter we want a forecast view. No dates yet.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| orders_extract | RETRY OK | 18 | 4,512,656 | 3.1 |
| dq_checks | OK | 5 | 4,114,100 | 9.0 |
| dashboard_refresh | SKIPPED | 38 | 2,784,014 | 5.4 |
| region_rollup | OK | 22 | 6,384,742 | 7.2 |
