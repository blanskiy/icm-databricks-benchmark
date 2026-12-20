# Run log, 2026-08-14

Attendees: Ana, Tom.

- Job cost today: about 6 DBU. Within the daily limit.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- One query timed out at 14 minutes. It was a test query, not a scheduled job.
- The warehouse auto-stopped after 14 minutes idle, as configured.
- Data quality check passed: no null ship dates, no negative prices.
- Audit log review done. No unusual access this week.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| late_lines_report | SKIPPED | 1 | 3,040,009 | 5.4 |
| dq_checks | OK | 11 | 11,865 | 8.6 |
| priority_list | OK | 34 | 2,044,998 | 7.5 |
| express_kpis | RETRY OK | 26 | 4,968,744 | 2.1 |
