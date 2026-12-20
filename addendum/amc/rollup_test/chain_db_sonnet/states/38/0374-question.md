# Questions from users, 2027-06-10

Attendees: Lee, Omar.

- Q from Lee: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Q from Lee: why do two dashboards differ? One used ship date, one order date. Explained.
- Q from Lee: what does AOV mean? Answered with the definition in metrics.md.
- Q from Omar: is the region the customer's or the supplier's? Customer's, per rules.md.
- Q from Omar: can we show top 10 nations? Yes, order by metric, ties by key.
- Someone used calendar year where fiscal year was meant in a slide. Slide fixed. No rule change.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dashboard_refresh | OK | 17 | 8,321,256 | 8.8 |
| orders_extract | SKIPPED | 18 | 725,160 | 0.4 |
| region_rollup | OK | 18 | 3,259,014 | 2.9 |
| late_lines_report | OK | 15 | 3,735,738 | 5.8 |
| revenue_daily | SKIPPED | 32 | 8,328,660 | 8.3 |
| customer_sync | OK | 7 | 607,761 | 0.4 |
| returns_check | OK | 14 | 2,628,881 | 7.1 |
