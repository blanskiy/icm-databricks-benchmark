# Questions from users, 2027-01-04

Attendees: Ana, Tom.

- Q from Tom: can we show top 10 nations? Yes, order by metric, ties by key.
- Q from Ana: why do two dashboards differ? One used ship date, one order date. Explained.
- Q from Ana: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Q from Ana: what does AOV mean? Answered with the definition in metrics.md.
- Q from Tom: is the region the customer's or the supplier's? Customer's, per rules.md.
- We may move the nightly job to 2 AM. To be discussed.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dashboard_refresh | SKIPPED | 11 | 5,799,513 | 6.4 |
| revenue_daily | OK | 33 | 7,481,598 | 2.3 |
| customer_sync | OK | 29 | 7,669,473 | 8.1 |
| region_rollup | OK | 36 | 6,463,317 | 8.8 |
