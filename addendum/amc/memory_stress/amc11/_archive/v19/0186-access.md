# Access requests, 2026-09-21

Attendees: Mia, Lee.

- Lee asked for write access to the gold schema. Denied: read-only for analysts.
- Mia asked for read access to samples.tpch. Granted through the analysts group.
- Service principal for the dashboard was rotated. Old secret disabled.
- Q from Mia: what does AOV mean? Answered with the definition in metrics.md.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dq_checks | SKIPPED | 36 | 4,508,867 | 8.8 |
| revenue_daily | SKIPPED | 35 | 3,605,027 | 3.2 |
| dashboard_refresh | OK | 22 | 8,368,157 | 8.8 |
| priority_list | RETRY OK | 37 | 5,103,894 | 0.7 |
| express_kpis | SKIPPED | 35 | 7,819,345 | 7.9 |
| late_lines_report | OK | 35 | 8,843,345 | 8.2 |
| region_rollup | OK | 38 | 8,246,697 | 2.6 |
