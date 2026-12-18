# Planning, 2028-04-04

Attendees: Omar, Dana.

- Backlog grooming done. 8 items closed, 3 new.
- We may move the nightly job to 2 AM. To be discussed.
- We will review the alerting thresholds next month.
- Idea: add a data dictionary page. Omar will draft it.
- Next quarter we want a forecast view. No dates yet.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| region_rollup | SKIPPED | 13 | 6,653,656 | 3.2 |
| customer_sync | OK | 16 | 1,064,251 | 3.3 |
| priority_list | RETRY OK | 35 | 8,265,260 | 3.5 |
| returns_check | OK | 20 | 4,018,992 | 4.4 |
| late_lines_report | RETRY OK | 8 | 5,941,118 | 7.9 |
| dashboard_refresh | OK | 25 | 2,051,682 | 2.4 |
