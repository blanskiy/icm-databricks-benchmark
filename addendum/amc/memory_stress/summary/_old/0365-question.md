# Questions from users, 2027-05-28

Attendees: Priya, Sofia.

- Q from Sofia: is the region the customer's or the supplier's? Customer's, per rules.md.
- Q from Priya: what does AOV mean? Answered with the definition in metrics.md.
- Q from Priya: why do two dashboards differ? One used ship date, one order date. Explained.
- Q from Sofia: can we show top 10 nations? Yes, order by metric, ties by key.
- Q from Priya: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Reminder: tag every query in the shared folder with an owner.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| region_rollup | SKIPPED | 6 | 3,484,132 | 4.3 |
| priority_list | OK | 20 | 3,021,340 | 5.5 |
| orders_extract | OK | 15 | 5,314,709 | 6.5 |
| express_kpis | OK | 18 | 5,058,458 | 2.8 |
| returns_check | OK | 33 | 7,202,254 | 0.6 |
| dq_checks | OK | 37 | 8,060,994 | 7.8 |
| revenue_daily | OK | 5 | 8,460,123 | 0.5 |
