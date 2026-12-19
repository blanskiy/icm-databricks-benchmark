# Questions from users, 2026-05-14

Attendees: Raj, Ana.

- Q from Raj: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Q from Raj: why do two dashboards differ? One used ship date, one order date. Explained.
- Q from Ana: can we show top 10 nations? Yes, order by metric, ties by key.
- One query timed out at 39 minutes. It was a test query, not a scheduled job.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| late_lines_report | OK | 15 | 4,123,204 | 8.5 |
| express_kpis | SKIPPED | 6 | 425,558 | 0.5 |
| priority_list | RETRY OK | 36 | 4,387,901 | 3.6 |
| orders_extract | OK | 1 | 6,824,432 | 6.8 |
| region_rollup | OK | 14 | 1,078,127 | 3.7 |
