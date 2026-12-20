# Access requests, 2027-03-23

Attendees: Priya, Ana.

- Audit log review done. No unusual access this week.
- Priya asked for read access to samples.tpch. Granted through the analysts group.
- Ana asked for write access to the gold schema. Denied: read-only for analysts.
- Next quarter we want a forecast view. No dates yet.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| region_rollup | RETRY OK | 15 | 6,906,577 | 6.9 |
| orders_extract | OK | 22 | 6,065,366 | 4.1 |
| late_lines_report | OK | 37 | 7,591,032 | 4.4 |
| revenue_daily | SKIPPED | 12 | 1,653,255 | 4.4 |
| dashboard_refresh | OK | 8 | 8,936,699 | 4.1 |
