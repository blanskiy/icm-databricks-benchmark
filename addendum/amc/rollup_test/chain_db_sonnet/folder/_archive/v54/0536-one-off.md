# Ad hoc requests, 2028-01-24

Attendees: Tom, Sofia.

- Someone used calendar year where fiscal year was meant in a slide. Slide fixed. No rule change.
- Marketing pulled a list of customers with a balance over 6,500 for a campaign. This is a one-off list. It does NOT change the priority account rule.
- A partner asked for revenue in euros. We do not convert currency. Answer in dollars.
- Finance asked for a one-time report with 3 decimals for an audit sample. The normal rounding rule does not change.
- Regional team asked whether Egypt belongs to MIDDLE EAST or AFRICA. We follow the nation table as it is.
- Nightly revenue job ran in 4 minutes. 4737242 rows written. No errors.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| region_rollup | OK | 19 | 1,084,604 | 2.0 |
| customer_sync | SKIPPED | 6 | 4,835,587 | 0.3 |
| dq_checks | OK | 12 | 8,703,750 | 6.8 |
| revenue_daily | OK | 26 | 1,240,372 | 6.9 |
| orders_extract | RETRY OK | 39 | 8,739,509 | 6.2 |
