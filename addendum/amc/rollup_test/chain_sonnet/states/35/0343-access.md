# Access requests, 2027-04-28

Attendees: Mia, Priya.

- Service principal for the dashboard was rotated. Old secret disabled.
- Mia asked for read access to samples.tpch. Granted through the analysts group.
- Priya asked for write access to the gold schema. Denied: read-only for analysts.
- We agreed to keep standups to 15 minutes.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| customer_sync | OK | 10 | 8,214,240 | 3.8 |
| dashboard_refresh | OK | 19 | 1,937,261 | 6.2 |
| region_rollup | SKIPPED | 31 | 5,774,618 | 8.2 |
| express_kpis | SKIPPED | 10 | 7,053,308 | 8.3 |
| revenue_daily | OK | 13 | 6,759,489 | 6.7 |
| late_lines_report | SKIPPED | 1 | 5,467,447 | 2.6 |
