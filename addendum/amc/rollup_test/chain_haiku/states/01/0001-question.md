# Questions from users, 2026-01-05

Attendees: Ken, Tom.

- Q from Ken: why do two dashboards differ? One used ship date, one order date. Explained.
- Q from Tom: is the region the customer's or the supplier's? Customer's, per rules.md.
- Q from Ken: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Q from Ken: what does AOV mean? Answered with the definition in metrics.md.
- Q from Tom: can we show top 10 nations? Yes, order by metric, ties by key.
- Service principal for the dashboard was rotated. Old secret disabled.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| priority_list | OK | 24 | 1,987,409 | 2.4 |
| region_rollup | OK | 31 | 1,585,771 | 6.7 |
| late_lines_report | SKIPPED | 1 | 7,117,985 | 9.3 |
| dq_checks | OK | 7 | 3,249,938 | 9.2 |
| returns_check | OK | 36 | 1,334,370 | 4.5 |
