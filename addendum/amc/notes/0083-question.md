# Questions from users, 2026-04-29

Attendees: Priya, Raj.

- Q from Priya: what does AOV mean? Answered with the definition in metrics.md.
- Q from Raj: can we show top 10 nations? Yes, order by metric, ties by key.
- Q from Raj: is the region the customer's or the supplier's? Customer's, per rules.md.
- Q from Priya: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Raj asked for write access to the gold schema. Denied: read-only for analysts.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| revenue_daily | RETRY OK | 36 | 5,430,827 | 3.0 |
| returns_check | OK | 18 | 1,242,484 | 2.1 |
| customer_sync | SKIPPED | 32 | 2,048,774 | 2.6 |
| dashboard_refresh | SKIPPED | 4 | 4,449,911 | 8.1 |
