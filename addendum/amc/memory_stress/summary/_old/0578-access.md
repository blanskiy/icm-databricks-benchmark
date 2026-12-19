# Access requests, 2028-03-22

Attendees: Omar, Raj.

- Raj asked for write access to the gold schema. Denied: read-only for analysts.
- Service principal for the dashboard was rotated. Old secret disabled.
- Audit log review done. No unusual access this week.
- Marketing pulled a list of customers with a balance over 4,000 for a campaign. This is a one-off list. It does NOT change the priority account rule.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| revenue_daily | OK | 9 | 2,020,059 | 2.8 |
| late_lines_report | OK | 8 | 7,879,881 | 5.5 |
| customer_sync | OK | 17 | 1,134,629 | 5.8 |
| dq_checks | OK | 21 | 6,112,072 | 2.8 |
