# Ad hoc requests, 2026-08-20

Attendees: Ana, Tom.

- Sales asked if SHIP could count as express. No decision. Keep the current rule.
- Marketing pulled a list of customers with a balance over 6,500 for a campaign. This is a one-off list. It does NOT change the priority account rule.
- A partner asked for revenue in euros. We do not convert currency. Answer in dollars.
- Finance asked for a one-time report with 3 decimals for an audit sample. The normal rounding rule does not change.
- Regional team asked whether Egypt belongs to MIDDLE EAST or AFRICA. We follow the nation table as it is.
- Row counts match the source for lineitem, orders and customer.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| orders_extract | OK | 23 | 504,641 | 9.0 |
| late_lines_report | OK | 5 | 1,156,888 | 4.4 |
| customer_sync | OK | 34 | 2,152,403 | 4.0 |
| dashboard_refresh | SKIPPED | 28 | 7,260,492 | 2.4 |
| priority_list | OK | 36 | 5,767,893 | 3.8 |
| revenue_daily | OK | 23 | 4,574,836 | 0.9 |
