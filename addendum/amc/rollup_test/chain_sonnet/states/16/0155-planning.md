# Planning, 2026-08-07

Attendees: Dana, Priya.

- Backlog grooming done. 7 items closed, 6 new.
- Next quarter we want a forecast view. No dates yet.
- We may move the nightly job to 2 AM. To be discussed.
- We will review the alerting thresholds next month.
- Idea: add a data dictionary page. Dana will draft it.
- One query timed out at 16 minutes. It was a test query, not a scheduled job.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dq_checks | OK | 19 | 4,582,716 | 2.8 |
| customer_sync | OK | 8 | 3,598,526 | 5.3 |
| orders_extract | RETRY OK | 39 | 2,469,894 | 7.0 |
| region_rollup | OK | 31 | 3,824,656 | 1.9 |
