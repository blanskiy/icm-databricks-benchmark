# Questions from users, 2026-08-11

Attendees: Omar, Mia.

- Q from Omar: why do two dashboards differ? One used ship date, one order date. Explained.
- Q from Mia: is the region the customer's or the supplier's? Customer's, per rules.md.
- Q from Omar: what does AOV mean? Answered with the definition in metrics.md.
- Q from Mia: can we show top 10 nations? Yes, order by metric, ties by key.
- Q from Omar: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- The warehouse auto-stopped after 37 minutes idle, as configured.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dq_checks | OK | 28 | 2,903,937 | 6.4 |
| dashboard_refresh | OK | 19 | 8,723,602 | 4.0 |
| late_lines_report | OK | 26 | 167,124 | 4.8 |
| returns_check | SKIPPED | 39 | 4,435,224 | 4.9 |
| customer_sync | RETRY OK | 33 | 6,801,595 | 7.1 |
