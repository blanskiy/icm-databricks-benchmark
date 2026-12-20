# Questions from users, 2027-01-29

Attendees: Raj, Mia.

- Q from Raj: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Q from Raj: why do two dashboards differ? One used ship date, one order date. Explained.
- Q from Raj: what does AOV mean? Answered with the definition in metrics.md.
- Q from Mia: can we show top 10 nations? Yes, order by metric, ties by key.
- Mia asked for write access to the gold schema. Denied: read-only for analysts.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| late_lines_report | OK | 35 | 4,562,560 | 1.9 |
| express_kpis | OK | 20 | 8,344,705 | 6.8 |
| orders_extract | RETRY OK | 40 | 6,221,605 | 5.6 |
| customer_sync | RETRY OK | 15 | 6,057,527 | 7.6 |
| dashboard_refresh | OK | 4 | 3,822,244 | 7.7 |
