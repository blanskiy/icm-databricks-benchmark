# Planning, 2028-01-25

Attendees: Lee, Tom.

- Next quarter we want a forecast view. No dates yet.
- Backlog grooming done. 9 items closed, 6 new.
- We may move the nightly job to 2 AM. To be discussed.
- Idea: add a data dictionary page. Lee will draft it.
- We will review the alerting thresholds next month.
- Q from Tom: can we show top 10 nations? Yes, order by metric, ties by key.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| customer_sync | SKIPPED | 35 | 6,818,141 | 6.4 |
| returns_check | OK | 10 | 4,847,138 | 1.2 |
| dq_checks | OK | 39 | 7,656,261 | 8.0 |
| revenue_daily | OK | 2 | 388,369 | 3.4 |
| region_rollup | RETRY OK | 12 | 8,110,751 | 1.2 |
| priority_list | OK | 39 | 3,522,702 | 5.1 |
