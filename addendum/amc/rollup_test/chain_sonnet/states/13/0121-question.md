# Questions from users, 2026-06-22

Attendees: Dana, Raj.

- Q from Raj: can we show top 10 nations? Yes, order by metric, ties by key.
- Q from Dana: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Q from Raj: is the region the customer's or the supplier's? Customer's, per rules.md.
- Dana asked for read access to samples.tpch. Granted through the analysts group.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| priority_list | SKIPPED | 24 | 6,675,256 | 8.2 |
| customer_sync | RETRY OK | 21 | 8,308,216 | 4.5 |
| region_rollup | OK | 19 | 2,432,390 | 7.9 |
| returns_check | RETRY OK | 35 | 5,955,276 | 1.5 |
| express_kpis | SKIPPED | 25 | 6,545,963 | 3.5 |
