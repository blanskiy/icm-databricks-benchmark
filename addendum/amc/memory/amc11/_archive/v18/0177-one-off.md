# Ad hoc requests, 2026-09-08

Attendees: Raj, Omar.

- Regional team asked whether Egypt belongs to MIDDLE EAST or AFRICA. We follow the nation table as it is.
- Finance asked for a one-time report with 3 decimals for an audit sample. The normal rounding rule does not change.
- Marketing pulled a list of customers with a balance over 6,000 for a campaign. This is a one-off list. It does NOT change the priority account rule.
- Row counts match the source for lineitem, orders and customer.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| region_rollup | OK | 29 | 3,161,313 | 4.4 |
| orders_extract | SKIPPED | 5 | 6,033,388 | 5.6 |
| dashboard_refresh | OK | 18 | 7,352,492 | 7.9 |
| priority_list | OK | 27 | 8,237,621 | 2.4 |
| customer_sync | OK | 34 | 974,294 | 8.5 |
