# Access requests, 2026-10-07

Attendees: Ana, Omar.

- Ana asked for read access to samples.tpch. Granted through the analysts group.
- Service principal for the dashboard was rotated. Old secret disabled.
- Omar asked for write access to the gold schema. Denied: read-only for analysts.
- Nightly revenue job ran in 26 minutes. 862587 rows written. No errors.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dashboard_refresh | SKIPPED | 22 | 8,578,080 | 9.4 |
| revenue_daily | OK | 36 | 5,236,329 | 1.7 |
| late_lines_report | RETRY OK | 28 | 2,355,895 | 8.1 |
| returns_check | SKIPPED | 21 | 8,238,648 | 7.2 |
| customer_sync | OK | 4 | 4,962,970 | 9.1 |
