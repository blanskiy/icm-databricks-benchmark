# Questions from users, 2026-07-29

Attendees: Priya, Lee.

- Q from Priya: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Q from Lee: can we show top 10 nations? Yes, order by metric, ties by key.
- Q from Priya: why do two dashboards differ? One used ship date, one order date. Explained.
- Q from Lee: is the region the customer's or the supplier's? Customer's, per rules.md.
- We will review the alerting thresholds next month.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| returns_check | RETRY OK | 5 | 4,457,339 | 4.4 |
| priority_list | RETRY OK | 21 | 6,055,741 | 6.9 |
| region_rollup | OK | 39 | 8,730,387 | 2.1 |
| express_kpis | OK | 23 | 2,278,999 | 2.9 |
| dq_checks | OK | 3 | 6,005,192 | 5.3 |
| customer_sync | OK | 14 | 8,805,715 | 2.0 |
