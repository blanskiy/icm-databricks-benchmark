# Ad hoc requests, 2026-01-05

Attendees: Raj, Sofia.

- Marketing pulled a list of customers with a balance over 9,000 for a campaign. This is a one-off list. It does NOT change the priority account rule.
- A partner asked for revenue in euros. We do not convert currency. Answer in dollars.
- Someone used calendar year where fiscal year was meant in a slide. Slide fixed. No rule change.
- Finance asked for a one-time report with 3 decimals for an audit sample. The normal rounding rule does not change.
- Q from Sofia: is the region the customer's or the supplier's? Customer's, per rules.md.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| customer_sync | SKIPPED | 20 | 6,789,001 | 2.6 |
| region_rollup | RETRY OK | 38 | 5,327,472 | 2.1 |
| dashboard_refresh | OK | 10 | 658,130 | 3.9 |
| orders_extract | OK | 26 | 6,223,130 | 6.9 |
