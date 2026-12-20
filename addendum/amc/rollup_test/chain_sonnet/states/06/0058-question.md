# Questions from users, 2026-03-25

Attendees: Priya, Sofia.

- Q from Priya: what does AOV mean? Answered with the definition in metrics.md.
- Q from Priya: why do two dashboards differ? One used ship date, one order date. Explained.
- Q from Sofia: is the region the customer's or the supplier's? Customer's, per rules.md.
- Service principal for the dashboard was rotated. Old secret disabled.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| express_kpis | OK | 35 | 3,598,534 | 8.7 |
| orders_extract | RETRY OK | 10 | 7,594,416 | 4.2 |
| dq_checks | OK | 13 | 1,916,604 | 4.7 |
| returns_check | OK | 19 | 145,696 | 0.2 |
| late_lines_report | RETRY OK | 39 | 1,148,205 | 4.4 |
| priority_list | OK | 24 | 73,754 | 4.2 |
