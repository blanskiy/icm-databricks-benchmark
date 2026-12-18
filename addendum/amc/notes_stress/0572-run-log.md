# Run log, 2028-03-14

Attendees: Sofia, Lee.

- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- Row counts match the source for lineitem, orders and customer.
- Data quality check passed: no null ship dates, no negative prices.
- Someone used calendar year where fiscal year was meant in a slide. Slide fixed. No rule change.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| customer_sync | RETRY OK | 27 | 3,900,095 | 6.5 |
| returns_check | OK | 23 | 402,037 | 2.1 |
| late_lines_report | RETRY OK | 8 | 2,913,271 | 8.2 |
| express_kpis | OK | 22 | 3,423,850 | 5.5 |
| dq_checks | RETRY OK | 21 | 8,357,900 | 8.8 |
| orders_extract | OK | 19 | 4,513,142 | 6.7 |
| region_rollup | OK | 35 | 5,934,523 | 5.0 |
