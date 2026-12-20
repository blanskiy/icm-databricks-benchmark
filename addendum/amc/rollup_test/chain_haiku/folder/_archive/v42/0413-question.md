# Questions from users, 2027-08-04

Attendees: Ken, Raj.

- Q from Ken: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Q from Raj: is the region the customer's or the supplier's? Customer's, per rules.md.
- Q from Ken: what does AOV mean? Answered with the definition in metrics.md.
- Q from Ken: why do two dashboards differ? One used ship date, one order date. Explained.
- Q from Raj: can we show top 10 nations? Yes, order by metric, ties by key.
- A partner asked for revenue in euros. We do not convert currency. Answer in dollars.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| customer_sync | RETRY OK | 13 | 1,626,658 | 6.3 |
| priority_list | OK | 15 | 2,036,586 | 0.5 |
| orders_extract | OK | 18 | 6,653,148 | 6.2 |
| late_lines_report | OK | 20 | 4,982,472 | 7.2 |
| express_kpis | OK | 40 | 1,788,512 | 0.3 |
