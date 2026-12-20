# Ad hoc requests, 2026-04-03

Attendees: Dana, Mia.

- Sales asked if SHIP could count as express. No decision. Keep the current rule.
- Regional team asked whether Egypt belongs to MIDDLE EAST or AFRICA. We follow the nation table as it is.
- Marketing pulled a list of customers with a balance over 6,000 for a campaign. This is a one-off list. It does NOT change the priority account rule.
- A partner asked for revenue in euros. We do not convert currency. Answer in dollars.
- Row counts match the source for lineitem, orders and customer.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| orders_extract | OK | 21 | 7,541,189 | 8.0 |
| region_rollup | OK | 28 | 5,366,127 | 4.7 |
| priority_list | OK | 15 | 5,234,867 | 5.3 |
| dq_checks | RETRY OK | 16 | 5,077,432 | 0.4 |
| express_kpis | OK | 8 | 4,032,324 | 7.2 |
| revenue_daily | OK | 23 | 493,995 | 8.9 |
| late_lines_report | OK | 19 | 6,718,896 | 4.6 |
