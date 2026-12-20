# Run log, 2026-12-17

Attendees: Sofia, Raj.

- One query timed out at 5 minutes. It was a test query, not a scheduled job.
- Data quality check passed: no null ship dates, no negative prices.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- Nightly revenue job ran in 5 minutes. 1946768 rows written. No errors.
- Row counts match the source for lineitem, orders and customer.
- Sales asked if SHIP could count as express. No decision. Keep the current rule.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| revenue_daily | OK | 1 | 6,105,625 | 8.4 |
| orders_extract | OK | 6 | 7,924,236 | 4.7 |
| late_lines_report | SKIPPED | 28 | 2,121,068 | 1.0 |
| express_kpis | OK | 13 | 4,891,859 | 8.9 |
| dashboard_refresh | OK | 25 | 7,846,791 | 8.5 |
| dq_checks | OK | 5 | 8,167,556 | 7.6 |
