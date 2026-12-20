# Run log, 2026-04-29

Attendees: Raj, Tom.

- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- Row counts match the source for lineitem, orders and customer.
- Job cost today: about 2 DBU. Within the daily limit.
- One query timed out at 44 minutes. It was a test query, not a scheduled job.
- Q from Tom: is the region the customer's or the supplier's? Customer's, per rules.md.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| customer_sync | OK | 3 | 2,215,864 | 5.9 |
| orders_extract | RETRY OK | 36 | 6,612,312 | 0.2 |
| dq_checks | OK | 21 | 4,349,007 | 8.0 |
| revenue_daily | OK | 23 | 3,859,100 | 7.6 |
