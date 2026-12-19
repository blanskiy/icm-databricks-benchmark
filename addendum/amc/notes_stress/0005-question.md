# Questions from users, 2026-01-09

Attendees: Tom, Ana.

- Q from Ana: can we show top 10 nations? Yes, order by metric, ties by key.
- Q from Tom: why do two dashboards differ? One used ship date, one order date. Explained.
- Q from Tom: what does AOV mean? Answered with the definition in metrics.md.
- Q from Ana: is the region the customer's or the supplier's? Customer's, per rules.md.
- Q from Tom: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Someone used calendar year where fiscal year was meant in a slide. Slide fixed. No rule change.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dashboard_refresh | OK | 20 | 675,139 | 6.0 |
| region_rollup | SKIPPED | 32 | 456,247 | 6.4 |
| late_lines_report | OK | 27 | 298,472 | 0.5 |
| dq_checks | OK | 10 | 4,292,564 | 7.6 |
| express_kpis | OK | 29 | 5,147,592 | 9.0 |
