# Questions from users, 2026-02-27

Attendees: Lee, Priya.

- Q from Lee: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Q from Priya: can we show top 10 nations? Yes, order by metric, ties by key.
- Q from Priya: is the region the customer's or the supplier's? Customer's, per rules.md.
- Q from Lee: what does AOV mean? Answered with the definition in metrics.md.
- Q from Lee: why do two dashboards differ? One used ship date, one order date. Explained.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| customer_sync | OK | 29 | 7,294,600 | 7.1 |
| orders_extract | RETRY OK | 23 | 8,967,133 | 4.0 |
| dashboard_refresh | RETRY OK | 35 | 1,897,721 | 1.5 |
| late_lines_report | SKIPPED | 29 | 4,355,138 | 3.5 |
| returns_check | OK | 20 | 4,307,196 | 2.2 |
