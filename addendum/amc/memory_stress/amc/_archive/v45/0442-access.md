# Access requests, 2027-09-14

Attendees: Omar, Mia.

- Omar asked for read access to samples.tpch. Granted through the analysts group.
- Service principal for the dashboard was rotated. Old secret disabled.
- Mia asked for write access to the gold schema. Denied: read-only for analysts.
- Audit log review done. No unusual access this week.
- Row counts match the source for lineitem, orders and customer.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| returns_check | RETRY OK | 31 | 2,534,722 | 2.8 |
| region_rollup | OK | 15 | 2,713,302 | 1.7 |
| late_lines_report | OK | 30 | 2,792,209 | 5.7 |
| dashboard_refresh | RETRY OK | 29 | 7,131,686 | 3.9 |
| revenue_daily | OK | 7 | 7,345,989 | 1.0 |
