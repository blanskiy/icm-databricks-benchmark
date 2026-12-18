# Questions from users, 2026-07-13

Attendees: Mia, Sofia.

- Q from Mia: why do two dashboards differ? One used ship date, one order date. Explained.
- Q from Sofia: can we show top 10 nations? Yes, order by metric, ties by key.
- Q from Mia: what does AOV mean? Answered with the definition in metrics.md.
- Q from Sofia: is the region the customer's or the supplier's? Customer's, per rules.md.
- Q from Mia: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Finance asked for a one-time report with 3 decimals for an audit sample. The normal rounding rule does not change.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| returns_check | OK | 11 | 138,776 | 4.8 |
| customer_sync | SKIPPED | 27 | 3,994,144 | 5.6 |
| dq_checks | OK | 39 | 2,116,343 | 3.4 |
| orders_extract | OK | 34 | 2,103,621 | 7.7 |
| dashboard_refresh | OK | 20 | 7,857,623 | 0.6 |
| late_lines_report | OK | 19 | 3,043,436 | 0.9 |
| express_kpis | SKIPPED | 22 | 7,249,523 | 5.4 |
