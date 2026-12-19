# Ad hoc requests, 2026-04-16

Attendees: Mia, Omar.

- Marketing pulled a list of customers with a balance over 4,000 for a campaign. This is a one-off list. It does NOT change the priority account rule.
- Someone used calendar year where fiscal year was meant in a slide. Slide fixed. No rule change.
- Sales asked if SHIP could count as express. No decision. Keep the current rule.
- Regional team asked whether Egypt belongs to MIDDLE EAST or AFRICA. We follow the nation table as it is.
- Finance asked for a one-time report with 3 decimals for an audit sample. The normal rounding rule does not change.
- Q from Mia: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| orders_extract | OK | 34 | 7,078,797 | 2.4 |
| priority_list | OK | 21 | 4,927,723 | 1.6 |
| region_rollup | OK | 1 | 3,277,250 | 8.4 |
| dq_checks | OK | 16 | 731,148 | 7.3 |
| customer_sync | OK | 37 | 1,446,726 | 6.4 |
| returns_check | RETRY OK | 18 | 6,970,241 | 2.5 |
