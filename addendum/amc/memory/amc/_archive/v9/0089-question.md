# Questions from users, 2026-05-07

Attendees: Dana, Ana.

- Q from Ana: is the region the customer's or the supplier's? Customer's, per rules.md.
- Q from Dana: what does AOV mean? Answered with the definition in metrics.md.
- Q from Ana: can we show top 10 nations? Yes, order by metric, ties by key.
- Dana asked for read access to samples.tpch. Granted through the analysts group.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| express_kpis | OK | 6 | 4,867,053 | 9.5 |
| revenue_daily | RETRY OK | 24 | 2,248,237 | 6.4 |
| region_rollup | RETRY OK | 2 | 6,195,209 | 8.9 |
| dq_checks | RETRY OK | 12 | 2,906,071 | 8.7 |
| orders_extract | OK | 15 | 5,219,979 | 9.0 |
