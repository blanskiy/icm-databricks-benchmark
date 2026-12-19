# Questions from users, 2026-03-11

Attendees: Ana, Priya.

- Q from Priya: can we show top 10 nations? Yes, order by metric, ties by key.
- Q from Ana: what does AOV mean? Answered with the definition in metrics.md.
- Q from Ana: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Q from Priya: is the region the customer's or the supplier's? Customer's, per rules.md.
- Q from Ana: why do two dashboards differ? One used ship date, one order date. Explained.
- Ana asked for read access to samples.tpch. Granted through the analysts group.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| customer_sync | SKIPPED | 18 | 6,049,040 | 8.3 |
| dq_checks | OK | 5 | 4,103,222 | 2.4 |
| revenue_daily | OK | 38 | 26,309 | 8.3 |
| priority_list | OK | 16 | 7,825,634 | 7.3 |
| express_kpis | OK | 25 | 322,416 | 6.5 |
| orders_extract | SKIPPED | 12 | 1,407,004 | 3.5 |
| late_lines_report | OK | 32 | 2,893,661 | 7.0 |
