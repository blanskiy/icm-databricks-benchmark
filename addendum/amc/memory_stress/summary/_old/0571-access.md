# Access requests, 2028-03-13

Attendees: Lee, Sofia.

- Service principal for the dashboard was rotated. Old secret disabled.
- Lee asked for read access to samples.tpch. Granted through the analysts group.
- Sofia asked for write access to the gold schema. Denied: read-only for analysts.
- Data quality check passed: no null ship dates, no negative prices.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| priority_list | OK | 8 | 1,443,553 | 9.5 |
| dashboard_refresh | SKIPPED | 4 | 5,676,357 | 1.5 |
| customer_sync | OK | 25 | 3,213,397 | 3.0 |
| dq_checks | OK | 7 | 6,686,200 | 6.4 |
