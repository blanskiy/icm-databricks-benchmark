# Access requests, 2027-10-05

Attendees: Dana, Priya.

- Dana asked for read access to samples.tpch. Granted through the analysts group.
- Audit log review done. No unusual access this week.
- Service principal for the dashboard was rotated. Old secret disabled.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| revenue_daily | RETRY OK | 4 | 929,554 | 4.4 |
| customer_sync | OK | 1 | 2,595,767 | 9.2 |
| late_lines_report | SKIPPED | 19 | 2,511,708 | 7.7 |
| region_rollup | SKIPPED | 5 | 4,234,016 | 4.6 |
| priority_list | OK | 23 | 3,962,778 | 6.2 |
