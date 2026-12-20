# Questions from users, 2026-02-10

Attendees: Raj, Sofia.

- Q from Raj: why do two dashboards differ? One used ship date, one order date. Explained.
- Q from Raj: what does AOV mean? Answered with the definition in metrics.md.
- Q from Raj: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Q from Sofia: is the region the customer's or the supplier's? Customer's, per rules.md.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| returns_check | RETRY OK | 25 | 2,750,112 | 8.1 |
| revenue_daily | OK | 1 | 167,330 | 4.2 |
| region_rollup | OK | 7 | 417,890 | 2.8 |
| late_lines_report | OK | 5 | 3,589,150 | 1.9 |
| dq_checks | OK | 31 | 3,584,851 | 7.3 |
| priority_list | OK | 10 | 6,849,330 | 1.7 |
