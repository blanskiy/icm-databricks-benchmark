# Questions from users, 2026-01-12

Attendees: Sofia, Priya.

- Q from Priya: can we show top 10 nations? Yes, order by metric, ties by key.
- Q from Sofia: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Q from Sofia: why do two dashboards differ? One used ship date, one order date. Explained.
- Q from Priya: is the region the customer's or the supplier's? Customer's, per rules.md.
- Q from Sofia: what does AOV mean? Answered with the definition in metrics.md.
- Job cost today: about 5 DBU. Within the daily limit.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| express_kpis | SKIPPED | 23 | 4,697,894 | 6.4 |
| region_rollup | OK | 23 | 4,911,401 | 0.9 |
| customer_sync | RETRY OK | 25 | 2,127,706 | 5.1 |
| priority_list | OK | 12 | 6,533,198 | 3.5 |
