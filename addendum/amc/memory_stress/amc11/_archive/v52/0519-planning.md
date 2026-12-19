# Planning, 2027-12-30

Attendees: Dana, Tom.

- We will review the alerting thresholds next month.
- We may move the nightly job to 2 AM. To be discussed.
- Next quarter we want a forecast view. No dates yet.
- Backlog grooming done. 6 items closed, 4 new.
- Data quality check passed: no null ship dates, no negative prices.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| express_kpis | OK | 8 | 8,735,079 | 0.4 |
| orders_extract | SKIPPED | 15 | 3,333,735 | 6.1 |
| dq_checks | OK | 39 | 8,923,369 | 0.4 |
| region_rollup | OK | 27 | 8,703,376 | 0.8 |
| priority_list | OK | 28 | 4,646,991 | 8.7 |
