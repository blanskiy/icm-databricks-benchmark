# Planning, 2026-03-16

Attendees: Omar, Ken.

- We may move the nightly job to 2 AM. To be discussed.
- Next quarter we want a forecast view. No dates yet.
- We will review the alerting thresholds next month.
- Idea: add a data dictionary page. Omar will draft it.
- One query timed out at 15 minutes. It was a test query, not a scheduled job.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dq_checks | OK | 20 | 4,825,515 | 7.9 |
| orders_extract | RETRY OK | 37 | 5,280,269 | 0.8 |
| customer_sync | OK | 9 | 2,315,802 | 0.7 |
| dashboard_refresh | SKIPPED | 14 | 1,458,050 | 8.4 |
