# Run log, 2028-01-04

Attendees: Tom, Raj.

- Row counts match the source for lineitem, orders and customer.
- Nightly revenue job ran in 5 minutes. 1467976 rows written. No errors.
- Job cost today: about 20 DBU. Within the daily limit.
- The demo for the sales team moved to next Tuesday.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| orders_extract | SKIPPED | 13 | 7,398,575 | 0.3 |
| dashboard_refresh | RETRY OK | 40 | 6,941,985 | 0.4 |
| customer_sync | RETRY OK | 4 | 2,876,700 | 6.6 |
| revenue_daily | SKIPPED | 25 | 5,915,101 | 1.8 |
| region_rollup | RETRY OK | 37 | 914,608 | 6.3 |
| returns_check | OK | 4 | 5,510,078 | 5.8 |
