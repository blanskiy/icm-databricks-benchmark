# Questions from users, 2026-07-13

Attendees: Lee, Dana.

- Q from Lee: why do two dashboards differ? One used ship date, one order date. Explained.
- Q from Dana: can we show top 10 nations? Yes, order by metric, ties by key.
- Q from Lee: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Q from Dana: is the region the customer's or the supplier's? Customer's, per rules.md.
- Finance asked for a one-time report with 3 decimals for an audit sample. The normal rounding rule does not change.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| orders_extract | OK | 25 | 2,087,650 | 8.1 |
| late_lines_report | OK | 35 | 1,150,588 | 0.9 |
| revenue_daily | RETRY OK | 2 | 6,602,052 | 8.0 |
| region_rollup | SKIPPED | 21 | 4,384,851 | 8.6 |
