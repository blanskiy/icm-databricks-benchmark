# Questions from users, 2026-07-08

Attendees: Raj, Mia.

- Q from Raj: why do two dashboards differ? One used ship date, one order date. Explained.
- Q from Mia: is the region the customer's or the supplier's? Customer's, per rules.md.
- Q from Raj: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Q from Mia: can we show top 10 nations? Yes, order by metric, ties by key.
- Q from Raj: what does AOV mean? Answered with the definition in metrics.md.
- Service principal for the dashboard was rotated. Old secret disabled.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| revenue_daily | OK | 20 | 6,763,786 | 5.1 |
| dq_checks | OK | 20 | 1,334,363 | 2.9 |
| priority_list | OK | 36 | 8,777,044 | 8.6 |
| customer_sync | OK | 11 | 5,470,822 | 8.0 |
| dashboard_refresh | SKIPPED | 17 | 563,411 | 6.2 |
