# Ad hoc requests, 2026-07-22

Attendees: Dana, Omar.

- Finance asked for a one-time report with 3 decimals for an audit sample. The normal rounding rule does not change.
- A partner asked for revenue in euros. We do not convert currency. Answer in dollars.
- Marketing pulled a list of customers with a balance over 4,000 for a campaign. This is a one-off list. It does NOT change the priority account rule.
- Regional team asked whether Egypt belongs to MIDDLE EAST or AFRICA. We follow the nation table as it is.
- Someone used calendar year where fiscal year was meant in a slide. Slide fixed. No rule change.
- Q from Dana: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| customer_sync | OK | 3 | 5,156,332 | 8.9 |
| orders_extract | SKIPPED | 33 | 103,423 | 0.9 |
| region_rollup | OK | 22 | 548,457 | 0.5 |
| express_kpis | OK | 12 | 7,924,474 | 8.1 |
| dq_checks | OK | 32 | 8,650,410 | 2.0 |
