# Questions from users, 2026-03-24

Attendees: Ken, Omar.

- Q from Ken: what does AOV mean? Answered with the definition in metrics.md.
- Q from Omar: is the region the customer's or the supplier's? Customer's, per rules.md.
- Q from Ken: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Q from Ken: why do two dashboards differ? One used ship date, one order date. Explained.
- Ken asked for read access to samples.tpch. Granted through the analysts group.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| customer_sync | OK | 39 | 8,795,030 | 2.5 |
| returns_check | OK | 12 | 4,933,438 | 6.0 |
| dashboard_refresh | SKIPPED | 7 | 1,118,992 | 8.1 |
| region_rollup | RETRY OK | 1 | 1,658,203 | 1.7 |
| revenue_daily | SKIPPED | 13 | 4,280,484 | 3.4 |
