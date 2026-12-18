# Ad hoc requests, 2026-06-23

Attendees: Sofia, Omar.

- Marketing pulled a list of customers with a balance over 6,000 for a campaign. This is a one-off list. It does NOT change the priority account rule.
- Sales asked if SHIP could count as express. No decision. Keep the current rule.
- Regional team asked whether Egypt belongs to MIDDLE EAST or AFRICA. We follow the nation table as it is.
- Row counts match the source for lineitem, orders and customer.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| revenue_daily | OK | 13 | 6,284,967 | 9.2 |
| orders_extract | SKIPPED | 19 | 1,734,975 | 1.6 |
| late_lines_report | OK | 10 | 2,123,238 | 9.4 |
| returns_check | OK | 28 | 6,759,721 | 2.6 |
| dq_checks | RETRY OK | 38 | 4,363,271 | 6.6 |
| priority_list | OK | 20 | 1,571,270 | 1.0 |
