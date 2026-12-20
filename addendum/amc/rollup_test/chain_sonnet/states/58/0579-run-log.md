# Run log, 2028-03-23

Attendees: Ana, Lee.

- The warehouse auto-stopped after 27 minutes idle, as configured.
- Row counts match the source for lineitem, orders and customer.
- Nightly revenue job ran in 27 minutes. 4874843 rows written. No errors.
- One query timed out at 27 minutes. It was a test query, not a scheduled job.
- Q from Lee: can we show top 10 nations? Yes, order by metric, ties by key.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| orders_extract | OK | 35 | 8,771,162 | 3.3 |
| late_lines_report | OK | 40 | 4,764,578 | 4.1 |
| dashboard_refresh | RETRY OK | 22 | 6,035,251 | 7.5 |
| returns_check | RETRY OK | 29 | 4,243,053 | 8.4 |
| dq_checks | OK | 19 | 4,031,126 | 7.7 |
| region_rollup | OK | 31 | 8,961,746 | 9.1 |
