# Questions from users, 2026-01-07

Attendees: Omar, Lee.

- Q from Omar: why do two dashboards differ? One used ship date, one order date. Explained.
- Q from Lee: is the region the customer's or the supplier's? Customer's, per rules.md.
- Q from Omar: what does AOV mean? Answered with the definition in metrics.md.
- Q from Lee: can we show top 10 nations? Yes, order by metric, ties by key.
- Q from Omar: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Idea: add a data dictionary page. Omar will draft it.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dq_checks | SKIPPED | 31 | 8,983,152 | 3.7 |
| priority_list | SKIPPED | 13 | 5,648,167 | 2.5 |
| orders_extract | RETRY OK | 38 | 5,688,123 | 1.8 |
| late_lines_report | OK | 19 | 3,328,250 | 5.2 |
