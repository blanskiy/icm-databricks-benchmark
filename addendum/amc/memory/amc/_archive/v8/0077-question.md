# Questions from users, 2026-04-21

Attendees: Priya, Lee.

- Q from Priya: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Q from Lee: can we show top 10 nations? Yes, order by metric, ties by key.
- Q from Lee: is the region the customer's or the supplier's? Customer's, per rules.md.
- Q from Priya: why do two dashboards differ? One used ship date, one order date. Explained.
- Q from Priya: what does AOV mean? Answered with the definition in metrics.md.
- We may move the nightly job to 2 AM. To be discussed.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| revenue_daily | OK | 37 | 6,631,964 | 1.8 |
| returns_check | OK | 30 | 8,563,766 | 1.5 |
| dq_checks | RETRY OK | 12 | 6,720,330 | 4.9 |
| customer_sync | SKIPPED | 36 | 5,699,833 | 3.7 |
| dashboard_refresh | OK | 24 | 7,793,877 | 7.9 |
| region_rollup | SKIPPED | 38 | 931,595 | 0.8 |
| orders_extract | SKIPPED | 33 | 8,358,751 | 0.4 |
