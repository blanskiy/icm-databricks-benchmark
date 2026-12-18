# Questions from users, 2026-12-16

Attendees: Ana, Ken.

- Q from Ana: why do two dashboards differ? One used ship date, one order date. Explained.
- Q from Ken: can we show top 10 nations? Yes, order by metric, ties by key.
- Q from Ana: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Q from Ana: what does AOV mean? Answered with the definition in metrics.md.
- Ken is out on Friday. Ana covers the morning checks.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| region_rollup | OK | 40 | 6,999,109 | 0.3 |
| customer_sync | OK | 15 | 8,889,794 | 4.7 |
| returns_check | SKIPPED | 29 | 7,761,392 | 6.2 |
| dq_checks | SKIPPED | 31 | 7,585,081 | 5.2 |
| revenue_daily | OK | 14 | 2,666,676 | 8.6 |
| orders_extract | OK | 25 | 6,181,662 | 3.8 |
| priority_list | RETRY OK | 1 | 2,599,256 | 2.0 |
