# Ad hoc requests, 2027-05-26

Attendees: Lee, Raj.

- Regional team asked whether Egypt belongs to MIDDLE EAST or AFRICA. We follow the nation table as it is.
- Sales asked if SHIP could count as express. No decision. Keep the current rule.
- Someone used calendar year where fiscal year was meant in a slide. Slide fixed. No rule change.
- A partner asked for revenue in euros. We do not convert currency. Answer in dollars.
- Finance asked for a one-time report with 3 decimals for an audit sample. The normal rounding rule does not change.
- Data quality check passed: no null ship dates, no negative prices.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| orders_extract | OK | 7 | 8,511,627 | 7.1 |
| dq_checks | OK | 36 | 3,883,501 | 5.5 |
| revenue_daily | RETRY OK | 38 | 6,219,401 | 5.5 |
| express_kpis | OK | 24 | 1,651,182 | 8.0 |
