# Questions from users, 2026-07-21

Attendees: Ana, Priya.

- Q from Priya: can we show top 10 nations? Yes, order by metric, ties by key.
- Q from Ana: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Q from Ana: why do two dashboards differ? One used ship date, one order date. Explained.
- Q from Priya: is the region the customer's or the supplier's? Customer's, per rules.md.
- Q from Ana: what does AOV mean? Answered with the definition in metrics.md.
- Job cost today: about 28 DBU. Within the daily limit.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| region_rollup | OK | 5 | 885,862 | 4.0 |
| dq_checks | OK | 8 | 2,792,789 | 0.6 |
| returns_check | OK | 34 | 4,695,180 | 9.2 |
| revenue_daily | RETRY OK | 9 | 5,705,274 | 1.1 |
| express_kpis | OK | 32 | 3,491,678 | 2.1 |
| customer_sync | SKIPPED | 23 | 4,786,105 | 8.7 |
| dashboard_refresh | RETRY OK | 30 | 3,848,295 | 7.6 |
