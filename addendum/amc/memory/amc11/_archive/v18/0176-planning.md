# Planning, 2026-09-07

Attendees: Ana, Tom.

- Idea: add a data dictionary page. Ana will draft it.
- Backlog grooming done. 5 items closed, 5 new.
- Next quarter we want a forecast view. No dates yet.
- We may move the nightly job to 2 AM. To be discussed.
- We will review the alerting thresholds next month.
- Q from Ana: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| customer_sync | OK | 11 | 4,672,431 | 2.9 |
| orders_extract | OK | 29 | 7,004,785 | 2.3 |
| revenue_daily | RETRY OK | 31 | 5,706,790 | 0.6 |
| late_lines_report | OK | 19 | 628,255 | 6.3 |
| region_rollup | OK | 38 | 3,121,302 | 4.8 |
