# Run log, 2027-12-02

Attendees: Dana, Omar.

- Nightly revenue job ran in 25 minutes. 1976644 rows written. No errors.
- Data quality check passed: no null ship dates, no negative prices.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- Idea: add a data dictionary page. Dana will draft it.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dq_checks | OK | 31 | 7,743,947 | 6.7 |
| dashboard_refresh | RETRY OK | 8 | 2,202,986 | 1.9 |
| region_rollup | SKIPPED | 18 | 8,838,839 | 3.6 |
| revenue_daily | SKIPPED | 22 | 338,587 | 5.2 |
