# Ad hoc requests, 2027-10-26

Attendees: Raj, Omar.

- Marketing pulled a list of customers with a balance over 6,500 for a campaign. This is a one-off list. It does NOT change the priority account rule.
- Regional team asked whether Egypt belongs to MIDDLE EAST or AFRICA. We follow the nation table as it is.
- Finance asked for a one-time report with 3 decimals for an audit sample. The normal rounding rule does not change.
- Row counts match the source for lineitem, orders and customer.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| late_lines_report | OK | 30 | 5,488,486 | 6.8 |
| orders_extract | RETRY OK | 22 | 3,004,184 | 8.2 |
| dashboard_refresh | SKIPPED | 37 | 1,809,313 | 6.4 |
| priority_list | OK | 18 | 3,440,376 | 7.2 |
| express_kpis | OK | 40 | 2,992,879 | 5.7 |
| dq_checks | OK | 3 | 1,754,386 | 3.1 |
| region_rollup | RETRY OK | 28 | 8,709,725 | 6.2 |
