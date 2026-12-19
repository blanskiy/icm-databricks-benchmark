# Access requests, 2026-10-08

Attendees: Priya, Lee.

- Priya asked for read access to samples.tpch. Granted through the analysts group.
- Lee asked for write access to the gold schema. Denied: read-only for analysts.
- Service principal for the dashboard was rotated. Old secret disabled.
- Regional team asked whether Egypt belongs to MIDDLE EAST or AFRICA. We follow the nation table as it is.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| priority_list | OK | 17 | 6,046,062 | 8.1 |
| dq_checks | OK | 21 | 8,388,536 | 4.3 |
| customer_sync | OK | 11 | 1,936,360 | 4.7 |
| revenue_daily | OK | 30 | 2,157,409 | 9.2 |
| late_lines_report | OK | 14 | 7,080,019 | 9.4 |
| region_rollup | OK | 33 | 7,232,530 | 5.6 |
| orders_extract | RETRY OK | 24 | 1,953,618 | 5.1 |
