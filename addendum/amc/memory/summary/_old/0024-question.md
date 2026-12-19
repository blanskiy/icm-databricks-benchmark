# Questions from users, 2026-02-05

Attendees: Sofia, Omar.

- Q from Sofia: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Q from Sofia: what does AOV mean? Answered with the definition in metrics.md.
- Q from Sofia: why do two dashboards differ? One used ship date, one order date. Explained.
- Q from Omar: can we show top 10 nations? Yes, order by metric, ties by key.
- Q from Omar: is the region the customer's or the supplier's? Customer's, per rules.md.
- Marketing pulled a list of customers with a balance over 6,000 for a campaign. This is a one-off list. It does NOT change the priority account rule.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| express_kpis | OK | 14 | 1,698,118 | 5.9 |
| priority_list | SKIPPED | 40 | 5,388,016 | 8.8 |
| returns_check | OK | 40 | 3,668,053 | 6.1 |
| dq_checks | SKIPPED | 12 | 6,508,911 | 0.9 |
| orders_extract | SKIPPED | 12 | 8,461,718 | 8.0 |
| revenue_daily | OK | 29 | 3,519,876 | 6.0 |
