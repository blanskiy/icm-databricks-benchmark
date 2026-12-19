# Questions from users, 2026-08-14

Attendees: Lee, Sofia.

- Q from Sofia: can we show top 10 nations? Yes, order by metric, ties by key.
- Q from Sofia: is the region the customer's or the supplier's? Customer's, per rules.md.
- Q from Lee: what does AOV mean? Answered with the definition in metrics.md.
- Q from Lee: why do two dashboards differ? One used ship date, one order date. Explained.
- Q from Lee: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- The warehouse auto-stopped after 15 minutes idle, as configured.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dq_checks | OK | 1 | 8,062,446 | 0.6 |
| priority_list | RETRY OK | 31 | 5,110,694 | 6.7 |
| customer_sync | SKIPPED | 31 | 1,711,368 | 2.4 |
| orders_extract | RETRY OK | 8 | 7,234,337 | 8.9 |
| returns_check | RETRY OK | 19 | 4,484,053 | 2.9 |
| revenue_daily | OK | 34 | 236,769 | 5.9 |
