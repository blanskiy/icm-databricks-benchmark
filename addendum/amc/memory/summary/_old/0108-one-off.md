# Ad hoc requests, 2026-06-03

Attendees: Ana, Omar.

- Regional team asked whether Egypt belongs to MIDDLE EAST or AFRICA. We follow the nation table as it is.
- Finance asked for a one-time report with 3 decimals for an audit sample. The normal rounding rule does not change.
- Sales asked if SHIP could count as express. No decision. Keep the current rule.
- Row counts match the source for lineitem, orders and customer.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| revenue_daily | OK | 26 | 8,530,450 | 9.5 |
| late_lines_report | OK | 19 | 5,896,382 | 4.9 |
| region_rollup | RETRY OK | 32 | 754,947 | 3.6 |
| dq_checks | OK | 21 | 6,524,196 | 0.2 |
| express_kpis | OK | 15 | 4,197,265 | 7.5 |
| customer_sync | RETRY OK | 37 | 414,182 | 4.1 |
