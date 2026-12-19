# Questions from users, 2026-07-23

Attendees: Priya, Lee.

- Q from Priya: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Q from Lee: can we show top 10 nations? Yes, order by metric, ties by key.
- Q from Priya: what does AOV mean? Answered with the definition in metrics.md.
- Q from Priya: why do two dashboards differ? One used ship date, one order date. Explained.
- Data quality check passed: no null ship dates, no negative prices.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| revenue_daily | SKIPPED | 10 | 5,596,500 | 3.4 |
| customer_sync | OK | 31 | 5,659,675 | 2.8 |
| returns_check | OK | 37 | 240,613 | 6.7 |
| dq_checks | SKIPPED | 24 | 4,996,568 | 3.8 |
| orders_extract | RETRY OK | 8 | 7,270,355 | 4.3 |
| region_rollup | OK | 38 | 5,291,866 | 7.0 |
