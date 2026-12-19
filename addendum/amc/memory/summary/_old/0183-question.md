# Questions from users, 2026-09-16

Attendees: Ana, Mia.

- Q from Mia: can we show top 10 nations? Yes, order by metric, ties by key.
- Q from Ana: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Q from Ana: why do two dashboards differ? One used ship date, one order date. Explained.
- Q from Ana: what does AOV mean? Answered with the definition in metrics.md.
- Q from Mia: is the region the customer's or the supplier's? Customer's, per rules.md.
- The demo for the sales team moved to next Tuesday.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| revenue_daily | OK | 28 | 5,765,867 | 2.9 |
| orders_extract | OK | 28 | 4,617,596 | 9.0 |
| returns_check | OK | 37 | 7,669,868 | 0.3 |
| region_rollup | OK | 9 | 7,365,945 | 7.3 |
| dashboard_refresh | RETRY OK | 24 | 5,523,150 | 1.5 |
