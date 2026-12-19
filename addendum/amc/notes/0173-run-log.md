# Run log, 2026-09-02

Attendees: Lee, Omar.

- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- Data quality check passed: no null ship dates, no negative prices.
- One query timed out at 19 minutes. It was a test query, not a scheduled job.
- Row counts match the source for lineitem, orders and customer.
- Omar will pair with Lee on the SQL style guide.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dq_checks | OK | 3 | 8,240,552 | 1.3 |
| priority_list | OK | 5 | 8,645,113 | 3.6 |
| region_rollup | OK | 31 | 2,387,478 | 2.3 |
| dashboard_refresh | OK | 2 | 5,968,588 | 3.8 |
