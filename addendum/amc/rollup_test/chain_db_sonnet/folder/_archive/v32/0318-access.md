# Access requests, 2027-03-24

Attendees: Mia, Dana.

- Audit log review done. No unusual access this week.
- Dana asked for write access to the gold schema. Denied: read-only for analysts.
- Mia asked for read access to samples.tpch. Granted through the analysts group.
- Service principal for the dashboard was rotated. Old secret disabled.
- Finance asked for a one-time report with 3 decimals for an audit sample. The normal rounding rule does not change.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dq_checks | OK | 9 | 2,903,887 | 2.8 |
| orders_extract | RETRY OK | 36 | 1,943,177 | 5.6 |
| express_kpis | OK | 19 | 2,761,679 | 2.7 |
| revenue_daily | OK | 31 | 7,327,560 | 9.2 |
| region_rollup | RETRY OK | 1 | 5,997,336 | 8.3 |
| dashboard_refresh | RETRY OK | 20 | 2,440,897 | 2.7 |
| late_lines_report | OK | 33 | 8,263,062 | 4.5 |
