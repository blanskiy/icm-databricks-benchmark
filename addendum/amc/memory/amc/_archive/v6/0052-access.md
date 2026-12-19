# Access requests, 2026-03-17

Attendees: Tom, Mia.

- Service principal for the dashboard was rotated. Old secret disabled.
- Audit log review done. No unusual access this week.
- Mia asked for write access to the gold schema. Denied: read-only for analysts.
- A partner asked for revenue in euros. We do not convert currency. Answer in dollars.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| priority_list | RETRY OK | 37 | 8,269,871 | 5.4 |
| revenue_daily | OK | 18 | 1,537,953 | 2.1 |
| dashboard_refresh | OK | 38 | 8,254,339 | 3.0 |
| late_lines_report | SKIPPED | 9 | 4,553,718 | 5.8 |
| orders_extract | RETRY OK | 16 | 5,658,929 | 7.9 |
| returns_check | OK | 39 | 8,450,151 | 0.3 |
| customer_sync | OK | 10 | 827,049 | 4.8 |
