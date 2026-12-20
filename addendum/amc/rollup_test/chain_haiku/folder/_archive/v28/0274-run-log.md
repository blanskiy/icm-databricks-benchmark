# Run log, 2027-01-21

Attendees: Dana, Ana.

- Job cost today: about 10 DBU. Within the daily limit.
- Data quality check passed: no null ship dates, no negative prices.
- Nightly revenue job ran in 34 minutes. 1651874 rows written. No errors.
- Service principal for the dashboard was rotated. Old secret disabled.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| revenue_daily | SKIPPED | 33 | 5,962,496 | 4.6 |
| customer_sync | SKIPPED | 16 | 4,463,119 | 2.3 |
| late_lines_report | OK | 10 | 6,275,283 | 2.4 |
| returns_check | OK | 31 | 2,432,625 | 4.2 |
| dashboard_refresh | OK | 19 | 2,065,880 | 7.1 |
| dq_checks | RETRY OK | 23 | 3,879,251 | 4.4 |
| orders_extract | OK | 15 | 5,427,935 | 7.1 |
