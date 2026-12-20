# Questions from users, 2026-10-20

Attendees: Omar, Sofia.

- Q from Omar: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Q from Sofia: is the region the customer's or the supplier's? Customer's, per rules.md.
- Q from Sofia: can we show top 10 nations? Yes, order by metric, ties by key.
- Q from Omar: why do two dashboards differ? One used ship date, one order date. Explained.
- Service principal for the dashboard was rotated. Old secret disabled.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| express_kpis | OK | 5 | 1,837,994 | 2.0 |
| orders_extract | SKIPPED | 2 | 2,243,119 | 3.8 |
| late_lines_report | SKIPPED | 20 | 6,138,488 | 5.1 |
| customer_sync | OK | 12 | 439,144 | 2.2 |
| priority_list | OK | 31 | 2,643,268 | 2.3 |
