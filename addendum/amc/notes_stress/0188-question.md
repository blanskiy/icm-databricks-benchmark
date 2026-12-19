# Questions from users, 2026-09-23

Attendees: Ana, Dana.

- Q from Ana: what does AOV mean? Answered with the definition in metrics.md.
- Q from Ana: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Q from Ana: why do two dashboards differ? One used ship date, one order date. Explained.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| region_rollup | OK | 21 | 2,954,283 | 8.9 |
| express_kpis | OK | 36 | 8,367,304 | 7.6 |
| orders_extract | RETRY OK | 38 | 1,249,415 | 0.7 |
| dashboard_refresh | RETRY OK | 11 | 4,217,444 | 7.5 |
| late_lines_report | OK | 16 | 2,278,379 | 3.9 |
| priority_list | OK | 36 | 3,626,075 | 2.9 |
| customer_sync | OK | 25 | 5,722,298 | 9.4 |
