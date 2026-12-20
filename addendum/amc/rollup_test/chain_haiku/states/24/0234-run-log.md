# Run log, 2026-11-26

Attendees: Lee, Mia.

- The warehouse auto-stopped after 19 minutes idle, as configured.
- Job cost today: about 8 DBU. Within the daily limit.
- Data quality check passed: no null ship dates, no negative prices.
- One query timed out at 19 minutes. It was a test query, not a scheduled job.
- Q from Mia: can we show top 10 nations? Yes, order by metric, ties by key.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| customer_sync | RETRY OK | 11 | 8,508,203 | 2.2 |
| revenue_daily | OK | 24 | 1,278,867 | 3.1 |
| returns_check | SKIPPED | 38 | 3,864,552 | 7.7 |
| priority_list | OK | 35 | 1,262,955 | 5.8 |
