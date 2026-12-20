# Ad hoc requests, 2026-11-13

Attendees: Priya, Omar.

- Finance asked for a one-time report with 3 decimals for an audit sample. The normal rounding rule does not change.
- Someone used calendar year where fiscal year was meant in a slide. Slide fixed. No rule change.
- Regional team asked whether Egypt belongs to MIDDLE EAST or AFRICA. We follow the nation table as it is.
- A partner asked for revenue in euros. We do not convert currency. Answer in dollars.
- Q from Omar: is the region the customer's or the supplier's? Customer's, per rules.md.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| revenue_daily | RETRY OK | 26 | 2,601,342 | 6.3 |
| orders_extract | OK | 29 | 5,626,462 | 5.7 |
| returns_check | RETRY OK | 10 | 665,197 | 5.9 |
| region_rollup | OK | 10 | 4,560,570 | 7.9 |
| dq_checks | OK | 15 | 5,740,666 | 3.9 |
| express_kpis | OK | 22 | 511,475 | 2.3 |
| customer_sync | RETRY OK | 23 | 5,016,115 | 4.7 |
