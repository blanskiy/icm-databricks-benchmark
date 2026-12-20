# Ad hoc requests, 2027-11-15

Attendees: Priya, Tom.

- A partner asked for revenue in euros. We do not convert currency. Answer in dollars.
- Marketing pulled a list of customers with a balance over 9,000 for a campaign. This is a one-off list. It does NOT change the priority account rule.
- Sales asked if SHIP could count as express. No decision. Keep the current rule.
- Finance asked for a one-time report with 3 decimals for an audit sample. The normal rounding rule does not change.
- Regional team asked whether Egypt belongs to MIDDLE EAST or AFRICA. We follow the nation table as it is.
- Q from Tom: can we show top 10 nations? Yes, order by metric, ties by key.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| customer_sync | OK | 27 | 2,682,228 | 9.5 |
| priority_list | RETRY OK | 11 | 8,733,789 | 3.7 |
| dashboard_refresh | RETRY OK | 28 | 4,599,958 | 7.0 |
| region_rollup | OK | 33 | 8,621,481 | 4.9 |
| returns_check | RETRY OK | 24 | 1,780,938 | 7.3 |
| late_lines_report | OK | 10 | 80,740 | 9.3 |
