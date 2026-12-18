# Planning, 2027-03-02

Attendees: Ana, Lee.

- Idea: add a data dictionary page. Ana will draft it.
- Next quarter we want a forecast view. No dates yet.
- We will review the alerting thresholds next month.
- We may move the nightly job to 2 AM. To be discussed.
- Backlog grooming done. 2 items closed, 4 new.
- Data quality check passed: no null ship dates, no negative prices.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dq_checks | OK | 32 | 8,903,388 | 8.0 |
| orders_extract | OK | 24 | 5,535,838 | 6.9 |
| region_rollup | OK | 1 | 5,542,501 | 3.1 |
| express_kpis | SKIPPED | 31 | 7,261,023 | 7.5 |
| revenue_daily | RETRY OK | 21 | 6,753,372 | 5.3 |
| late_lines_report | RETRY OK | 12 | 2,670,342 | 2.0 |
| priority_list | OK | 22 | 2,247,079 | 1.9 |
