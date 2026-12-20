# Run log, 2027-12-27

Attendees: Ana, Dana.

- One query timed out at 40 minutes. It was a test query, not a scheduled job.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- Job cost today: about 6 DBU. Within the daily limit.
- Ana asked for read access to samples.tpch. Granted through the analysts group.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dashboard_refresh | OK | 31 | 982,978 | 3.4 |
| orders_extract | RETRY OK | 3 | 3,747,976 | 3.9 |
| dq_checks | OK | 28 | 4,386,127 | 5.6 |
| returns_check | SKIPPED | 36 | 6,803,651 | 0.4 |
| customer_sync | OK | 10 | 389,963 | 7.1 |
