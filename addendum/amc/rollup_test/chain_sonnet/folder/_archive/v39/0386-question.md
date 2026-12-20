# Questions from users, 2027-06-28

Attendees: Lee, Mia.

- Q from Lee: why do two dashboards differ? One used ship date, one order date. Explained.
- Q from Mia: is the region the customer's or the supplier's? Customer's, per rules.md.
- Q from Lee: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Q from Mia: can we show top 10 nations? Yes, order by metric, ties by key.
- Q from Lee: what does AOV mean? Answered with the definition in metrics.md.
- Idea: add a data dictionary page. Lee will draft it.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| returns_check | SKIPPED | 25 | 4,939,975 | 8.4 |
| region_rollup | RETRY OK | 16 | 8,708,627 | 7.2 |
| priority_list | OK | 14 | 929,856 | 6.6 |
| orders_extract | OK | 9 | 7,453,683 | 7.4 |
| dq_checks | SKIPPED | 6 | 2,865,251 | 2.0 |
