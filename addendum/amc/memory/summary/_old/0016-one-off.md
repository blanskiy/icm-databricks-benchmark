# Ad hoc requests, 2026-01-26

Attendees: Sofia, Mia.

- Regional team asked whether Egypt belongs to MIDDLE EAST or AFRICA. We follow the nation table as it is.
- Marketing pulled a list of customers with a balance over 4,000 for a campaign. This is a one-off list. It does NOT change the priority account rule.
- Someone used calendar year where fiscal year was meant in a slide. Slide fixed. No rule change.
- Sales asked if SHIP could count as express. No decision. Keep the current rule.
- Finance asked for a one-time report with 3 decimals for an audit sample. The normal rounding rule does not change.
- Data quality check passed: no null ship dates, no negative prices.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| orders_extract | SKIPPED | 26 | 81,498 | 8.7 |
| region_rollup | RETRY OK | 18 | 5,257,363 | 1.3 |
| dq_checks | RETRY OK | 4 | 7,235,175 | 4.1 |
| customer_sync | OK | 3 | 284,390 | 7.2 |
| express_kpis | RETRY OK | 15 | 5,340,044 | 2.3 |
| dashboard_refresh | SKIPPED | 29 | 8,195,401 | 7.2 |
| returns_check | OK | 3 | 3,657,157 | 8.0 |
