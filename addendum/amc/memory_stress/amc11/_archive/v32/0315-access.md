# Access requests, 2027-03-19

Attendees: Mia, Priya.

- Audit log review done. No unusual access this week.
- Priya asked for write access to the gold schema. Denied: read-only for analysts.
- Mia asked for read access to samples.tpch. Granted through the analysts group.
- The warehouse auto-stopped after 27 minutes idle, as configured.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| late_lines_report | RETRY OK | 11 | 882,034 | 3.1 |
| orders_extract | OK | 30 | 1,809,301 | 0.6 |
| revenue_daily | OK | 26 | 1,337,263 | 1.2 |
| returns_check | OK | 38 | 743,491 | 8.4 |
| customer_sync | OK | 17 | 4,069,212 | 0.6 |
| dashboard_refresh | OK | 36 | 2,120,165 | 5.7 |
| dq_checks | RETRY OK | 37 | 7,508,976 | 2.2 |
