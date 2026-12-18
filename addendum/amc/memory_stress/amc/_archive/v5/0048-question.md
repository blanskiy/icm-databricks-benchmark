# Questions from users, 2026-03-11

Attendees: Ana, Raj.

- Q from Ana: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Q from Raj: can we show top 10 nations? Yes, order by metric, ties by key.
- Q from Ana: why do two dashboards differ? One used ship date, one order date. Explained.
- Q from Ana: what does AOV mean? Answered with the definition in metrics.md.
- Q from Raj: is the region the customer's or the supplier's? Customer's, per rules.md.
- The warehouse auto-stopped after 34 minutes idle, as configured.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dq_checks | OK | 12 | 8,361,000 | 7.7 |
| dashboard_refresh | SKIPPED | 8 | 8,913,773 | 1.7 |
| customer_sync | OK | 18 | 8,270,008 | 8.6 |
| orders_extract | OK | 38 | 995 | 5.5 |
