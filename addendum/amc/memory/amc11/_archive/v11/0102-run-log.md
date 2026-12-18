# Run log, 2026-05-26

Attendees: Lee, Ana.

- Nightly revenue job ran in 27 minutes. 1241829 rows written. No errors.
- Row counts match the source for lineitem, orders and customer.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- Data quality check passed: no null ship dates, no negative prices.
- The warehouse auto-stopped after 27 minutes idle, as configured.
- Q from Ana: can we show top 10 nations? Yes, order by metric, ties by key.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| returns_check | OK | 11 | 8,188,709 | 9.4 |
| customer_sync | RETRY OK | 27 | 3,885,023 | 2.2 |
| late_lines_report | SKIPPED | 10 | 6,395,942 | 7.3 |
| region_rollup | OK | 18 | 2,213,206 | 9.3 |
| priority_list | RETRY OK | 31 | 1,491,344 | 1.3 |
| revenue_daily | OK | 28 | 2,461,273 | 6.1 |
| dq_checks | RETRY OK | 39 | 1,232,648 | 6.4 |
