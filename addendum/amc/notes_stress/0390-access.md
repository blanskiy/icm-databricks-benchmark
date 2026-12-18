# Access requests, 2027-07-02

Attendees: Omar, Ken.

- Service principal for the dashboard was rotated. Old secret disabled.
- Audit log review done. No unusual access this week.
- Omar asked for read access to samples.tpch. Granted through the analysts group.
- A partner asked for revenue in euros. We do not convert currency. Answer in dollars.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| customer_sync | SKIPPED | 21 | 769,755 | 8.9 |
| priority_list | OK | 25 | 5,454,482 | 0.9 |
| dashboard_refresh | OK | 26 | 3,704,514 | 7.6 |
| orders_extract | OK | 19 | 4,880,846 | 6.9 |
| dq_checks | SKIPPED | 36 | 671,925 | 5.9 |
| late_lines_report | RETRY OK | 17 | 4,835,009 | 0.7 |
| revenue_daily | SKIPPED | 17 | 3,556,801 | 6.5 |
