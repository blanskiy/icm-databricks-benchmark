# Access requests, 2027-12-06

Attendees: Dana, Omar.

- Omar asked for write access to the gold schema. Denied: read-only for analysts.
- Service principal for the dashboard was rotated. Old secret disabled.
- Dana asked for read access to samples.tpch. Granted through the analysts group.
- Omar will pair with Dana on the SQL style guide.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| priority_list | OK | 15 | 7,308,149 | 7.9 |
| dq_checks | RETRY OK | 35 | 4,381,525 | 9.0 |
| region_rollup | OK | 33 | 8,625,765 | 1.8 |
| revenue_daily | SKIPPED | 28 | 5,866,776 | 9.4 |
| orders_extract | OK | 6 | 8,650,782 | 6.1 |
| late_lines_report | OK | 30 | 7,320,454 | 8.7 |
| dashboard_refresh | OK | 17 | 7,783,281 | 6.3 |
