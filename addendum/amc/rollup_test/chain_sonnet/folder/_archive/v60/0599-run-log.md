# Run log, 2028-04-20

Attendees: Dana, Mia.

- Row counts match the source for lineitem, orders and customer.
- Data quality check passed: no null ship dates, no negative prices.
- Nightly revenue job ran in 26 minutes. 4619991 rows written. No errors.
- One query timed out at 26 minutes. It was a test query, not a scheduled job.
- Sales asked if SHIP could count as express. No decision. Keep the current rule.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| late_lines_report | OK | 10 | 4,576,806 | 8.3 |
| region_rollup | OK | 12 | 2,331,216 | 5.3 |
| priority_list | SKIPPED | 28 | 6,876,260 | 4.0 |
| revenue_daily | SKIPPED | 18 | 5,767,141 | 3.4 |
| dq_checks | OK | 10 | 2,796,018 | 1.4 |
