# Questions from users, 2028-03-24

Attendees: Priya, Ana.

- Q from Priya: what does AOV mean? Answered with the definition in metrics.md.
- Q from Priya: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Q from Ana: can we show top 10 nations? Yes, order by metric, ties by key.
- Q from Ana: is the region the customer's or the supplier's? Customer's, per rules.md.
- Nightly revenue job ran in 19 minutes. 841100 rows written. No errors.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| orders_extract | OK | 16 | 2,747,063 | 4.9 |
| express_kpis | OK | 19 | 7,690,468 | 7.5 |
| returns_check | OK | 7 | 6,782,603 | 5.6 |
| dashboard_refresh | OK | 10 | 6,615,018 | 0.4 |
| dq_checks | OK | 38 | 3,867,506 | 3.8 |
| late_lines_report | OK | 38 | 6,964,501 | 5.8 |
