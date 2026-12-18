# Questions from users, 2026-02-25

Attendees: Priya, Tom.

- Q from Priya: why do two dashboards differ? One used ship date, one order date. Explained.
- Q from Tom: is the region the customer's or the supplier's? Customer's, per rules.md.
- Q from Priya: what does AOV mean? Answered with the definition in metrics.md.
- Q from Priya: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Q from Tom: can we show top 10 nations? Yes, order by metric, ties by key.
- Reminder: tag every query in the shared folder with an owner.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| returns_check | OK | 29 | 4,140,596 | 6.8 |
| customer_sync | OK | 9 | 3,098,182 | 7.4 |
| dashboard_refresh | OK | 25 | 1,980,998 | 9.3 |
| express_kpis | OK | 19 | 4,092,316 | 0.6 |
| late_lines_report | RETRY OK | 9 | 8,376,004 | 0.3 |
| orders_extract | RETRY OK | 1 | 8,189,098 | 7.5 |
| revenue_daily | OK | 37 | 6,633,781 | 6.8 |
