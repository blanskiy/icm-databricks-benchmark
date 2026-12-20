# Run log, 2028-02-01

Attendees: Ana, Tom.

- One query timed out at 3 minutes. It was a test query, not a scheduled job.
- The warehouse auto-stopped after 3 minutes idle, as configured.
- Job cost today: about 28 DBU. Within the daily limit.
- Ana is working on the regional dashboard layout.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| late_lines_report | OK | 23 | 6,641,561 | 1.0 |
| dashboard_refresh | SKIPPED | 39 | 5,607,510 | 5.0 |
| priority_list | OK | 7 | 4,378,247 | 4.3 |
| returns_check | OK | 37 | 7,179,183 | 1.0 |
| revenue_daily | OK | 1 | 7,730,477 | 3.9 |
| express_kpis | RETRY OK | 32 | 4,378,668 | 7.9 |
