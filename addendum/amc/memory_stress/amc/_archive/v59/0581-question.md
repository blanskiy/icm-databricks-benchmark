# Questions from users, 2028-03-27

Attendees: Ana, Omar.

- Q from Ana: why do two dashboards differ? One used ship date, one order date. Explained.
- Q from Omar: is the region the customer's or the supplier's? Customer's, per rules.md.
- Q from Omar: can we show top 10 nations? Yes, order by metric, ties by key.
- We may move the nightly job to 2 AM. To be discussed.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dq_checks | OK | 26 | 3,774,214 | 9.5 |
| customer_sync | SKIPPED | 10 | 8,275,084 | 5.1 |
| orders_extract | OK | 12 | 4,421,437 | 4.7 |
| revenue_daily | SKIPPED | 15 | 1,787,076 | 3.3 |
| returns_check | SKIPPED | 29 | 2,811,115 | 5.1 |
| region_rollup | RETRY OK | 7 | 4,842,998 | 3.3 |
