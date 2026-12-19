# Questions from users, 2026-02-18

Attendees: Mia, Ken.

- Q from Mia: why do two dashboards differ? One used ship date, one order date. Explained.
- Q from Ken: is the region the customer's or the supplier's? Customer's, per rules.md.
- Q from Ken: can we show top 10 nations? Yes, order by metric, ties by key.
- Q from Mia: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Ken will pair with Mia on the SQL style guide.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dashboard_refresh | SKIPPED | 12 | 1,033,043 | 4.2 |
| orders_extract | RETRY OK | 29 | 1,942,490 | 5.7 |
| region_rollup | SKIPPED | 27 | 5,715,747 | 2.1 |
| express_kpis | OK | 26 | 7,394,226 | 4.0 |
| revenue_daily | OK | 8 | 4,469,157 | 0.3 |
