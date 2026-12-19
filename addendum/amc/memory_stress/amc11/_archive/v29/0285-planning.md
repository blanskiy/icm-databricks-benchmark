# Planning, 2027-02-05

Attendees: Ana, Tom.

- Next quarter we want a forecast view. No dates yet.
- Backlog grooming done. 2 items closed, 3 new.
- We will review the alerting thresholds next month.
- Idea: add a data dictionary page. Ana will draft it.
- We may move the nightly job to 2 AM. To be discussed.
- One query timed out at 15 minutes. It was a test query, not a scheduled job.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| region_rollup | OK | 12 | 85,448 | 7.5 |
| express_kpis | OK | 7 | 5,086,094 | 2.8 |
| revenue_daily | OK | 3 | 8,311,552 | 2.9 |
| priority_list | OK | 19 | 1,522,217 | 7.2 |
| dq_checks | OK | 33 | 3,521,377 | 1.8 |
