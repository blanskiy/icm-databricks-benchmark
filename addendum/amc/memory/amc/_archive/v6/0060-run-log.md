# Run log, 2026-03-27

Attendees: Lee, Sofia.

- Data quality check passed: no null ship dates, no negative prices.
- Nightly revenue job ran in 16 minutes. 1363947 rows written. No errors.
- Job cost today: about 13 DBU. Within the daily limit.
- Row counts match the source for lineitem, orders and customer.
- Q from Sofia: is the region the customer's or the supplier's? Customer's, per rules.md.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| region_rollup | OK | 25 | 3,598,023 | 5.1 |
| revenue_daily | OK | 1 | 1,868,091 | 2.5 |
| returns_check | OK | 36 | 1,482,842 | 8.5 |
| dashboard_refresh | SKIPPED | 24 | 145,314 | 2.3 |
| customer_sync | OK | 1 | 5,632,493 | 9.2 |
| late_lines_report | OK | 23 | 7,009,939 | 7.9 |
| orders_extract | OK | 16 | 6,981,096 | 0.4 |
