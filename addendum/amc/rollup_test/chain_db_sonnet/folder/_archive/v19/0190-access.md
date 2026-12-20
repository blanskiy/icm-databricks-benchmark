# Access requests, 2026-09-25

Attendees: Raj, Priya.

- Audit log review done. No unusual access this week.
- Priya asked for write access to the gold schema. Denied: read-only for analysts.
- Service principal for the dashboard was rotated. Old secret disabled.
- Raj asked for read access to samples.tpch. Granted through the analysts group.
- Raj asked about the new laptop policy. Not our topic; sent to IT.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| late_lines_report | OK | 1 | 3,604,304 | 2.0 |
| express_kpis | RETRY OK | 2 | 6,314,142 | 6.2 |
| customer_sync | SKIPPED | 2 | 1,316,783 | 2.8 |
| orders_extract | OK | 6 | 6,214,012 | 8.0 |
| dq_checks | OK | 9 | 5,653,740 | 2.8 |
| revenue_daily | OK | 36 | 5,079,072 | 3.8 |
| dashboard_refresh | OK | 31 | 6,083,401 | 6.8 |
