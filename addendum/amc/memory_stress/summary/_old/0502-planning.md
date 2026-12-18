# Planning, 2027-12-07

Attendees: Tom, Priya.

- Next quarter we want a forecast view. No dates yet.
- Backlog grooming done. 3 items closed, 2 new.
- We will review the alerting thresholds next month.
- We may move the nightly job to 2 AM. To be discussed.
- Nightly revenue job ran in 18 minutes. 2755375 rows written. No errors.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dq_checks | SKIPPED | 38 | 1,121,537 | 9.2 |
| revenue_daily | OK | 5 | 8,807,834 | 0.9 |
| returns_check | OK | 14 | 5,224,906 | 8.1 |
| customer_sync | OK | 18 | 7,820,651 | 6.6 |
| orders_extract | OK | 10 | 6,500,862 | 3.1 |
| dashboard_refresh | OK | 11 | 5,095,865 | 9.0 |
| region_rollup | OK | 22 | 6,528,696 | 3.0 |
