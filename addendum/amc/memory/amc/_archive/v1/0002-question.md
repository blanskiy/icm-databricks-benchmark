# Questions from users, 2026-01-06

Attendees: Lee, Omar.

- Q from Lee: why do two dashboards differ? One used ship date, one order date. Explained.
- Q from Omar: is the region the customer's or the supplier's? Customer's, per rules.md.
- Q from Lee: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Job cost today: about 6 DBU. Within the daily limit.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dashboard_refresh | RETRY OK | 31 | 1,215,538 | 8.1 |
| orders_extract | OK | 9 | 6,280,828 | 6.5 |
| customer_sync | OK | 30 | 5,563,486 | 6.2 |
| returns_check | RETRY OK | 22 | 4,148,987 | 6.0 |
| region_rollup | OK | 34 | 5,821,266 | 4.3 |
| dq_checks | SKIPPED | 33 | 4,112,637 | 5.0 |
