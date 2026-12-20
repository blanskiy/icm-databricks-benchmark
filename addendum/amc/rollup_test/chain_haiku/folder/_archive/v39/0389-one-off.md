# Ad hoc requests, 2027-07-01

Attendees: Ken, Omar.

- A partner asked for revenue in euros. We do not convert currency. Answer in dollars.
- Regional team asked whether Egypt belongs to MIDDLE EAST or AFRICA. We follow the nation table as it is.
- Marketing pulled a list of customers with a balance over 6,500 for a campaign. This is a one-off list. It does NOT change the priority account rule.
- Finance asked for a one-time report with 3 decimals for an audit sample. The normal rounding rule does not change.
- Q from Ken: why do two dashboards differ? One used ship date, one order date. Explained.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| priority_list | OK | 36 | 6,019,883 | 1.5 |
| dashboard_refresh | SKIPPED | 15 | 8,493,228 | 8.6 |
| region_rollup | OK | 13 | 4,294,777 | 3.4 |
| orders_extract | OK | 32 | 6,770,450 | 5.6 |
| returns_check | OK | 22 | 6,259,676 | 3.7 |
| late_lines_report | RETRY OK | 10 | 714,584 | 2.6 |
