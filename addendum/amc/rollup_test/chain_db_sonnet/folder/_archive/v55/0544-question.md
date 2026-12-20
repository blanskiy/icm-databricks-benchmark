# Questions from users, 2028-02-03

Attendees: Omar, Mia.

- Q from Omar: what does AOV mean? Answered with the definition in metrics.md.
- Q from Mia: can we show top 10 nations? Yes, order by metric, ties by key.
- Q from Omar: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- We will review the alerting thresholds next month.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dq_checks | OK | 38 | 6,951,704 | 1.6 |
| priority_list | SKIPPED | 14 | 5,167,847 | 7.9 |
| returns_check | SKIPPED | 8 | 5,910,047 | 5.9 |
| late_lines_report | RETRY OK | 2 | 1,069,760 | 4.5 |
| region_rollup | OK | 7 | 1,141,424 | 5.2 |
| revenue_daily | OK | 1 | 6,635,867 | 1.1 |
| express_kpis | OK | 5 | 4,144,095 | 8.9 |
