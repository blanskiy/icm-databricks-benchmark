# Run log, 2026-02-12

Attendees: Ana, Tom.

- Row counts match the source for lineitem, orders and customer.
- One query timed out at 34 minutes. It was a test query, not a scheduled job.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- Someone used calendar year where fiscal year was meant in a slide. Slide fixed. No rule change.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| returns_check | OK | 40 | 8,974,596 | 0.4 |
| orders_extract | RETRY OK | 18 | 7,069,186 | 8.8 |
| revenue_daily | RETRY OK | 30 | 8,507,482 | 5.8 |
| dashboard_refresh | OK | 22 | 8,017,675 | 4.9 |
| express_kpis | OK | 4 | 2,711,922 | 6.8 |
