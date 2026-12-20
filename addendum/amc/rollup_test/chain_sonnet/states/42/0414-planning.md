# Planning, 2027-08-05

Attendees: Ana, Omar.

- Backlog grooming done. 2 items closed, 5 new.
- We will review the alerting thresholds next month.
- Idea: add a data dictionary page. Ana will draft it.
- Data quality check passed: no null ship dates, no negative prices.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| region_rollup | OK | 21 | 3,915,475 | 9.3 |
| customer_sync | RETRY OK | 18 | 3,625,143 | 1.9 |
| late_lines_report | OK | 37 | 7,360,305 | 1.4 |
| orders_extract | OK | 27 | 6,982,120 | 9.3 |
| dq_checks | OK | 32 | 5,030,251 | 6.0 |
