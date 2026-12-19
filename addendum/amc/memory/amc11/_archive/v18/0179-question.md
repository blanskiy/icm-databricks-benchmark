# Questions from users, 2026-09-10

Attendees: Mia, Raj.

- Q from Mia: why do two dashboards differ? One used ship date, one order date. Explained.
- Q from Mia: what does AOV mean? Answered with the definition in metrics.md.
- Q from Raj: can we show top 10 nations? Yes, order by metric, ties by key.
- Q from Raj: is the region the customer's or the supplier's? Customer's, per rules.md.
- Q from Mia: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Data quality check passed: no null ship dates, no negative prices.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| late_lines_report | RETRY OK | 26 | 5,698,340 | 4.4 |
| revenue_daily | OK | 12 | 729,318 | 8.2 |
| express_kpis | OK | 3 | 2,677,076 | 7.5 |
| region_rollup | OK | 2 | 6,829,818 | 3.1 |
| dashboard_refresh | RETRY OK | 6 | 5,282,535 | 8.7 |
