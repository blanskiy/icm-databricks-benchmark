# Questions from users, 2028-03-15

Attendees: Raj, Lee.

- Q from Raj: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Q from Raj: why do two dashboards differ? One used ship date, one order date. Explained.
- Q from Lee: can we show top 10 nations? Yes, order by metric, ties by key.
- Q from Lee: is the region the customer's or the supplier's? Customer's, per rules.md.
- Q from Raj: what does AOV mean? Answered with the definition in metrics.md.
- We will review the alerting thresholds next month.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| express_kpis | OK | 10 | 5,902,707 | 3.3 |
| region_rollup | SKIPPED | 8 | 722,009 | 3.1 |
| orders_extract | SKIPPED | 8 | 5,506,973 | 3.5 |
| dq_checks | OK | 28 | 1,450,017 | 3.9 |
| late_lines_report | OK | 13 | 1,361,134 | 7.1 |
