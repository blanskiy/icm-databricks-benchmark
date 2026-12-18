# Run log, 2026-07-23

Attendees: Ana, Dana.

- Nightly revenue job ran in 6 minutes. 708791 rows written. No errors.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- Job cost today: about 22 DBU. Within the daily limit.
- One query timed out at 6 minutes. It was a test query, not a scheduled job.
- The warehouse auto-stopped after 6 minutes idle, as configured.
- Regional team asked whether Egypt belongs to MIDDLE EAST or AFRICA. We follow the nation table as it is.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| express_kpis | OK | 27 | 2,894,238 | 0.6 |
| priority_list | OK | 21 | 6,119,718 | 2.3 |
| late_lines_report | OK | 24 | 7,037,398 | 8.8 |
| dq_checks | OK | 23 | 6,076,257 | 6.7 |
