# Ad hoc requests, 2027-06-22

Attendees: Dana, Sofia.

- Someone used calendar year where fiscal year was meant in a slide. Slide fixed. No rule change.
- Finance asked for a one-time report with 3 decimals for an audit sample. The normal rounding rule does not change.
- A partner asked for revenue in euros. We do not convert currency. Answer in dollars.
- Row counts match the source for lineitem, orders and customer.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| returns_check | OK | 33 | 6,368,554 | 6.0 |
| revenue_daily | OK | 15 | 2,095,066 | 1.3 |
| orders_extract | RETRY OK | 9 | 4,768,720 | 4.4 |
| priority_list | SKIPPED | 31 | 2,179,401 | 0.5 |
| express_kpis | OK | 11 | 4,512,337 | 1.5 |
| customer_sync | OK | 13 | 1,925,307 | 8.7 |
