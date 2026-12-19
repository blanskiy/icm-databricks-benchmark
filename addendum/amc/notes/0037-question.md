# Questions from users, 2026-02-24

Attendees: Ana, Tom.

- Q from Tom: is the region the customer's or the supplier's? Customer's, per rules.md.
- Q from Tom: can we show top 10 nations? Yes, order by metric, ties by key.
- Q from Ana: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Q from Ana: what does AOV mean? Answered with the definition in metrics.md.
- Q from Ana: why do two dashboards differ? One used ship date, one order date. Explained.
- Tom will pair with Ana on the SQL style guide.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| region_rollup | OK | 3 | 1,290,571 | 8.9 |
| dq_checks | OK | 6 | 8,569,590 | 3.1 |
| returns_check | OK | 19 | 7,572,261 | 2.1 |
| priority_list | OK | 7 | 7,595,964 | 4.2 |
