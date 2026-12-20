# Questions from users, 2027-03-17

Attendees: Sofia, Raj.

- Q from Sofia: what does AOV mean? Answered with the definition in metrics.md.
- Q from Raj: can we show top 10 nations? Yes, order by metric, ties by key.
- Q from Sofia: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Service principal for the dashboard was rotated. Old secret disabled.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| express_kpis | OK | 20 | 1,991,069 | 0.4 |
| dashboard_refresh | RETRY OK | 1 | 7,263,940 | 6.5 |
| region_rollup | OK | 17 | 5,731,049 | 1.0 |
| customer_sync | RETRY OK | 35 | 7,459,315 | 0.5 |
| priority_list | OK | 21 | 8,159,586 | 4.9 |
