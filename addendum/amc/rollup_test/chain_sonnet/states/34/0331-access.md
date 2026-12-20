# Access requests, 2027-04-12

Attendees: Dana, Raj.

- Service principal for the dashboard was rotated. Old secret disabled.
- Dana asked for read access to samples.tpch. Granted through the analysts group.
- Audit log review done. No unusual access this week.
- One query timed out at 16 minutes. It was a test query, not a scheduled job.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| express_kpis | RETRY OK | 31 | 3,356,615 | 8.1 |
| region_rollup | OK | 15 | 499,788 | 0.4 |
| late_lines_report | SKIPPED | 3 | 5,591,342 | 3.2 |
| returns_check | OK | 40 | 6,937,452 | 4.3 |
| dashboard_refresh | OK | 39 | 5,331,350 | 6.9 |
| revenue_daily | OK | 12 | 2,774,649 | 4.1 |
