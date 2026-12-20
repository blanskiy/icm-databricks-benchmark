# Questions from users, 2027-05-10

Attendees: Ken, Omar.

- Q from Omar: is the region the customer's or the supplier's? Customer's, per rules.md.
- Q from Ken: what does AOV mean? Answered with the definition in metrics.md.
- Q from Ken: why do two dashboards differ? One used ship date, one order date. Explained.
- Q from Ken: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Q from Omar: can we show top 10 nations? Yes, order by metric, ties by key.
- Ken asked about the new laptop policy. Not our topic; sent to IT.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| orders_extract | OK | 38 | 8,229,804 | 7.6 |
| dashboard_refresh | SKIPPED | 13 | 3,361,584 | 2.8 |
| dq_checks | SKIPPED | 14 | 3,503,873 | 7.4 |
| returns_check | OK | 2 | 356,975 | 8.8 |
| region_rollup | OK | 17 | 5,925,442 | 7.7 |
