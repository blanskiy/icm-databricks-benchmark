# Run log, 2026-08-18

Attendees: Omar, Priya.

- Job cost today: about 25 DBU. Within the daily limit.
- Row counts match the source for lineitem, orders and customer.
- Data quality check passed: no null ship dates, no negative prices.
- We may move the nightly job to 2 AM. To be discussed.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| orders_extract | SKIPPED | 27 | 6,796,211 | 8.2 |
| dq_checks | OK | 16 | 3,635,959 | 7.1 |
| returns_check | OK | 19 | 891,571 | 6.7 |
| revenue_daily | OK | 15 | 8,146,280 | 5.6 |
| late_lines_report | SKIPPED | 18 | 5,496,505 | 9.1 |
| dashboard_refresh | SKIPPED | 31 | 3,115,746 | 7.7 |
| region_rollup | SKIPPED | 9 | 4,296,884 | 3.1 |
