# Access requests, 2027-02-24

Attendees: Tom, Dana.

- Dana asked for write access to the gold schema. Denied: read-only for analysts.
- Service principal for the dashboard was rotated. Old secret disabled.
- Tom asked for read access to samples.tpch. Granted through the analysts group.
- Next quarter we want a forecast view. No dates yet.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| customer_sync | SKIPPED | 14 | 6,895,244 | 1.5 |
| orders_extract | OK | 7 | 8,084,258 | 1.2 |
| revenue_daily | SKIPPED | 22 | 1,941,230 | 6.2 |
| region_rollup | SKIPPED | 3 | 8,164,025 | 6.7 |
| dashboard_refresh | RETRY OK | 26 | 4,290,423 | 7.7 |
| late_lines_report | SKIPPED | 15 | 1,066,102 | 3.2 |
