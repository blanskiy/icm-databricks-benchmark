# Questions from users, 2026-05-13

Attendees: Lee, Mia.

- Q from Lee: what does AOV mean? Answered with the definition in metrics.md.
- Q from Lee: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Q from Mia: can we show top 10 nations? Yes, order by metric, ties by key.
- Nightly revenue job ran in 26 minutes. 1832968 rows written. No errors.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| region_rollup | OK | 37 | 5,627,067 | 3.5 |
| customer_sync | OK | 14 | 308,861 | 9.4 |
| returns_check | RETRY OK | 26 | 2,537,312 | 5.9 |
| late_lines_report | RETRY OK | 15 | 8,287,177 | 8.1 |
| express_kpis | RETRY OK | 35 | 623,890 | 5.4 |
| dq_checks | OK | 5 | 8,071,707 | 7.2 |
| orders_extract | SKIPPED | 23 | 2,403,966 | 7.2 |
