# Access requests, 2027-06-24

Attendees: Lee, Omar.

- Omar asked for write access to the gold schema. Denied: read-only for analysts.
- Lee asked for read access to samples.tpch. Granted through the analysts group.
- Audit log review done. No unusual access this week.
- Service principal for the dashboard was rotated. Old secret disabled.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dashboard_refresh | OK | 28 | 4,823,318 | 7.7 |
| revenue_daily | OK | 20 | 6,494,546 | 7.3 |
| region_rollup | OK | 23 | 5,808,029 | 8.8 |
| late_lines_report | RETRY OK | 37 | 1,079,889 | 7.3 |
| returns_check | OK | 18 | 2,806,190 | 2.8 |
