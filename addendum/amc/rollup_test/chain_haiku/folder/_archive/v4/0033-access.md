# Access requests, 2026-02-18

Attendees: Ken, Omar.

- Omar asked for write access to the gold schema. Denied: read-only for analysts.
- Service principal for the dashboard was rotated. Old secret disabled.
- Ken asked for read access to samples.tpch. Granted through the analysts group.
- Nightly revenue job ran in 25 minutes. 2645121 rows written. No errors.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dashboard_refresh | OK | 30 | 3,905,043 | 9.4 |
| priority_list | SKIPPED | 26 | 1,314,688 | 2.6 |
| customer_sync | OK | 23 | 1,425,259 | 4.8 |
| returns_check | RETRY OK | 5 | 6,509,034 | 5.4 |
