# Ad hoc requests, 2026-06-29

Attendees: Ken, Mia.

- Marketing pulled a list of customers with a balance over 4,000 for a campaign. This is a one-off list. It does NOT change the priority account rule.
- A partner asked for revenue in euros. We do not convert currency. Answer in dollars.
- Regional team asked whether Egypt belongs to MIDDLE EAST or AFRICA. We follow the nation table as it is.
- Q from Mia: is the region the customer's or the supplier's? Customer's, per rules.md.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| priority_list | OK | 3 | 6,219,139 | 0.6 |
| customer_sync | SKIPPED | 7 | 7,576,131 | 6.0 |
| orders_extract | OK | 16 | 3,273,441 | 5.6 |
| region_rollup | OK | 31 | 8,571,969 | 4.2 |
| dq_checks | OK | 6 | 291,520 | 5.7 |
