# Run log, 2027-07-19

Attendees: Ken, Lee.

- Row counts match the source for lineitem, orders and customer.
- Job cost today: about 29 DBU. Within the daily limit.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- Data quality check passed: no null ship dates, no negative prices.
- Nightly revenue job ran in 29 minutes. 2492060 rows written. No errors.
- Q from Lee: can we show top 10 nations? Yes, order by metric, ties by key.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| late_lines_report | SKIPPED | 10 | 8,569,313 | 2.5 |
| region_rollup | SKIPPED | 21 | 6,061,312 | 3.6 |
| dashboard_refresh | OK | 29 | 6,616,588 | 6.6 |
| revenue_daily | OK | 16 | 2,130,020 | 7.3 |
