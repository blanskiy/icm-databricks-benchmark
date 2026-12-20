# Questions from users, 2027-09-27

Attendees: Priya, Lee.

- Q from Lee: can we show top 10 nations? Yes, order by metric, ties by key.
- Q from Priya: what does AOV mean? Answered with the definition in metrics.md.
- Q from Lee: is the region the customer's or the supplier's? Customer's, per rules.md.
- Q from Priya: why do two dashboards differ? One used ship date, one order date. Explained.
- Lee will pair with Priya on the SQL style guide.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| orders_extract | RETRY OK | 26 | 1,975,318 | 3.4 |
| express_kpis | OK | 25 | 6,128,085 | 1.5 |
| returns_check | OK | 40 | 7,064,908 | 6.4 |
| revenue_daily | RETRY OK | 1 | 3,399,018 | 1.6 |
| priority_list | OK | 33 | 3,262,460 | 9.4 |
