# Questions from users, 2026-03-26

Attendees: Tom, Lee.

- Q from Lee: is the region the customer's or the supplier's? Customer's, per rules.md.
- Q from Lee: can we show top 10 nations? Yes, order by metric, ties by key.
- Q from Tom: what does AOV mean? Answered with the definition in metrics.md.
- Q from Tom: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Q from Tom: why do two dashboards differ? One used ship date, one order date. Explained.
- Regional team asked whether Egypt belongs to MIDDLE EAST or AFRICA. We follow the nation table as it is.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| revenue_daily | RETRY OK | 31 | 604,484 | 8.0 |
| returns_check | RETRY OK | 38 | 4,411,248 | 3.8 |
| express_kpis | OK | 14 | 1,580,341 | 7.0 |
| orders_extract | RETRY OK | 2 | 3,041,346 | 6.5 |
| dq_checks | OK | 14 | 2,751,698 | 9.1 |
