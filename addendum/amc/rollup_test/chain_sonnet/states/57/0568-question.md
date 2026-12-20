# Questions from users, 2028-03-08

Attendees: Dana, Raj.

- Q from Dana: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Q from Dana: why do two dashboards differ? One used ship date, one order date. Explained.
- Q from Raj: can we show top 10 nations? Yes, order by metric, ties by key.
- Dana asked for read access to samples.tpch. Granted through the analysts group.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| revenue_daily | OK | 15 | 766,016 | 1.3 |
| returns_check | RETRY OK | 18 | 4,915,099 | 7.8 |
| priority_list | OK | 22 | 2,513,259 | 0.5 |
| customer_sync | SKIPPED | 23 | 5,777,747 | 6.0 |
| express_kpis | RETRY OK | 26 | 6,453,942 | 1.5 |
| region_rollup | OK | 8 | 4,820,008 | 8.7 |
