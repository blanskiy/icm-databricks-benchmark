# Ad hoc requests, 2028-04-19

Attendees: Priya, Raj.

- Marketing pulled a list of customers with a balance over 4,000 for a campaign. This is a one-off list. It does NOT change the priority account rule.
- Regional team asked whether Egypt belongs to MIDDLE EAST or AFRICA. We follow the nation table as it is.
- A partner asked for revenue in euros. We do not convert currency. Answer in dollars.
- Q from Priya: what does AOV mean? Answered with the definition in metrics.md.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| region_rollup | OK | 8 | 1,229,539 | 2.6 |
| priority_list | RETRY OK | 13 | 3,976,941 | 4.1 |
| returns_check | RETRY OK | 22 | 2,014,119 | 4.2 |
| revenue_daily | OK | 8 | 7,185,261 | 7.7 |
| late_lines_report | OK | 5 | 4,267,354 | 4.3 |
| customer_sync | SKIPPED | 35 | 6,858,797 | 8.5 |
