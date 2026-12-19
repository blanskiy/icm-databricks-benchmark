# Questions from users, 2026-08-05

Attendees: Ana, Sofia.

- Q from Sofia: can we show top 10 nations? Yes, order by metric, ties by key.
- Q from Ana: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Q from Ana: what does AOV mean? Answered with the definition in metrics.md.
- Q from Ana: why do two dashboards differ? One used ship date, one order date. Explained.
- The warehouse auto-stopped after 36 minutes idle, as configured.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| revenue_daily | OK | 26 | 8,714,812 | 2.9 |
| returns_check | RETRY OK | 15 | 7,345,125 | 6.3 |
| orders_extract | SKIPPED | 15 | 4,661,284 | 3.3 |
| express_kpis | OK | 22 | 5,507,801 | 1.4 |
| late_lines_report | OK | 22 | 1,169,720 | 8.1 |
| priority_list | RETRY OK | 39 | 2,349,963 | 8.0 |
| region_rollup | OK | 22 | 6,913,235 | 7.6 |
