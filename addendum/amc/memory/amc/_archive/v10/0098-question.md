# Questions from users, 2026-05-20

Attendees: Ana, Tom.

- Q from Tom: is the region the customer's or the supplier's? Customer's, per rules.md.
- Q from Ana: what does AOV mean? Answered with the definition in metrics.md.
- Q from Ana: why do two dashboards differ? One used ship date, one order date. Explained.
- Q from Ana: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Q from Tom: can we show top 10 nations? Yes, order by metric, ties by key.
- Ana asked for read access to samples.tpch. Granted through the analysts group.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| customer_sync | OK | 39 | 1,689,809 | 8.1 |
| priority_list | OK | 9 | 3,076,654 | 0.7 |
| revenue_daily | OK | 4 | 3,099,813 | 6.6 |
| express_kpis | SKIPPED | 19 | 8,964,498 | 8.9 |
| late_lines_report | SKIPPED | 38 | 8,624,044 | 5.4 |
| orders_extract | OK | 33 | 3,854,069 | 5.5 |
