# Ad hoc requests, 2027-07-09

Attendees: Tom, Raj.

- Regional team asked whether Egypt belongs to MIDDLE EAST or AFRICA. We follow the nation table as it is.
- A partner asked for revenue in euros. We do not convert currency. Answer in dollars.
- Sales asked if SHIP could count as express. No decision. Keep the current rule.
- Finance asked for a one-time report with 3 decimals for an audit sample. The normal rounding rule does not change.
- Marketing pulled a list of customers with a balance over 6,000 for a campaign. This is a one-off list. It does NOT change the priority account rule.
- Nightly revenue job ran in 27 minutes. 889370 rows written. No errors.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| customer_sync | RETRY OK | 9 | 1,133,015 | 1.0 |
| returns_check | RETRY OK | 16 | 2,051,850 | 0.2 |
| priority_list | OK | 27 | 6,023,418 | 6.4 |
| express_kpis | OK | 34 | 4,269,153 | 4.7 |
| dashboard_refresh | OK | 33 | 5,033,658 | 4.2 |
