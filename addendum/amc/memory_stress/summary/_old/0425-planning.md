# Planning, 2027-08-20

Attendees: Ken, Dana.

- Idea: add a data dictionary page. Ken will draft it.
- Next quarter we want a forecast view. No dates yet.
- We will review the alerting thresholds next month.
- We may move the nightly job to 2 AM. To be discussed.
- Q from Ken: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| orders_extract | OK | 3 | 4,378,603 | 8.4 |
| customer_sync | OK | 13 | 6,071,656 | 2.4 |
| region_rollup | OK | 11 | 5,128,718 | 3.9 |
| revenue_daily | RETRY OK | 8 | 5,713,295 | 5.1 |
| priority_list | RETRY OK | 27 | 6,743,986 | 1.0 |
| dq_checks | SKIPPED | 36 | 8,724,250 | 6.6 |
