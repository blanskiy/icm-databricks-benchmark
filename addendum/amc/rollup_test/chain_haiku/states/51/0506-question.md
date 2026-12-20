# Questions from users, 2027-12-13

Attendees: Priya, Ana.

- Q from Priya: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Q from Priya: why do two dashboards differ? One used ship date, one order date. Explained.
- Q from Ana: is the region the customer's or the supplier's? Customer's, per rules.md.
- Row counts match the source for lineitem, orders and customer.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dashboard_refresh | OK | 5 | 4,306,136 | 9.1 |
| revenue_daily | OK | 13 | 468,893 | 3.6 |
| dq_checks | OK | 33 | 8,190,934 | 8.4 |
| returns_check | SKIPPED | 38 | 4,725,893 | 2.9 |
| region_rollup | RETRY OK | 22 | 4,850,971 | 2.5 |
| orders_extract | OK | 32 | 8,052,434 | 0.7 |
