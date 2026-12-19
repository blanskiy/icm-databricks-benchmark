# Questions from users, 2026-03-31

Attendees: Ken, Dana.

- Q from Dana: is the region the customer's or the supplier's? Customer's, per rules.md.
- Q from Ken: what does AOV mean? Answered with the definition in metrics.md.
- Q from Dana: can we show top 10 nations? Yes, order by metric, ties by key.
- Q from Ken: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Marketing pulled a list of customers with a balance over 9,000 for a campaign. This is a one-off list. It does NOT change the priority account rule.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| revenue_daily | OK | 24 | 3,820,065 | 9.4 |
| priority_list | OK | 6 | 4,178,128 | 1.9 |
| dq_checks | SKIPPED | 20 | 1,813,453 | 6.5 |
| region_rollup | OK | 5 | 7,146,406 | 0.6 |
