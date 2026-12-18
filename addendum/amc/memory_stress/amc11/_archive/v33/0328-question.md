# Questions from users, 2027-04-07

Attendees: Ana, Omar.

- Q from Ana: why do two dashboards differ? One used ship date, one order date. Explained.
- Q from Omar: is the region the customer's or the supplier's? Customer's, per rules.md.
- Q from Ana: what does AOV mean? Answered with the definition in metrics.md.
- Q from Omar: can we show top 10 nations? Yes, order by metric, ties by key.
- Q from Ana: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Data quality check passed: no null ship dates, no negative prices.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| express_kpis | OK | 35 | 6,577,923 | 7.4 |
| revenue_daily | OK | 20 | 8,734,544 | 9.5 |
| region_rollup | OK | 39 | 7,271,302 | 5.9 |
| customer_sync | OK | 28 | 3,068,543 | 8.2 |
| returns_check | OK | 30 | 4,254,324 | 7.4 |
