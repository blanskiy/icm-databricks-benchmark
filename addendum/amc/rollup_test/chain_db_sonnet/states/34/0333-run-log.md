# Run log, 2027-04-14

Attendees: Sofia, Ken.

- Nightly revenue job ran in 8 minutes. 3153446 rows written. No errors.
- One query timed out at 8 minutes. It was a test query, not a scheduled job.
- Row counts match the source for lineitem, orders and customer.
- We will review the alerting thresholds next month.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| region_rollup | OK | 8 | 5,315,876 | 0.8 |
| dashboard_refresh | RETRY OK | 12 | 6,212,434 | 1.9 |
| customer_sync | SKIPPED | 13 | 4,563,787 | 5.8 |
| returns_check | SKIPPED | 14 | 7,345,579 | 9.4 |
| revenue_daily | OK | 13 | 4,078,899 | 5.2 |
| orders_extract | OK | 37 | 5,629,590 | 6.1 |
| priority_list | RETRY OK | 2 | 4,456,125 | 5.6 |
