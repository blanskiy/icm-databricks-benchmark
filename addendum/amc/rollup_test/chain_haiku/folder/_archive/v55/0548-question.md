# Questions from users, 2028-02-09

Attendees: Omar, Raj.

- Q from Omar: why do two dashboards differ? One used ship date, one order date. Explained.
- Q from Raj: is the region the customer's or the supplier's? Customer's, per rules.md.
- Q from Omar: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- We will review the alerting thresholds next month.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| customer_sync | OK | 34 | 3,137,962 | 8.5 |
| returns_check | OK | 21 | 6,114,891 | 7.0 |
| late_lines_report | OK | 33 | 3,303,384 | 8.4 |
| dq_checks | OK | 28 | 1,102,337 | 5.0 |
| express_kpis | RETRY OK | 30 | 4,109,163 | 3.6 |
| dashboard_refresh | SKIPPED | 39 | 4,269,861 | 2.5 |
