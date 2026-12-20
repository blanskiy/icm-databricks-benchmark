# Planning, 2027-10-19

Attendees: Raj, Ken.

- We will review the alerting thresholds next month.
- Next quarter we want a forecast view. No dates yet.
- Idea: add a data dictionary page. Raj will draft it.
- Backlog grooming done. 9 items closed, 4 new.
- We may move the nightly job to 2 AM. To be discussed.
- Q from Ken: can we show top 10 nations? Yes, order by metric, ties by key.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| returns_check | OK | 15 | 8,125,645 | 1.4 |
| customer_sync | SKIPPED | 36 | 3,770,630 | 0.2 |
| revenue_daily | RETRY OK | 2 | 1,632,108 | 0.2 |
| orders_extract | OK | 29 | 7,079,491 | 5.6 |
| priority_list | OK | 4 | 4,291,265 | 7.0 |
