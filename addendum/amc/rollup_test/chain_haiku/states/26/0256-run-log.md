# Run log, 2026-12-28

Attendees: Tom, Ana.

- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- One query timed out at 47 minutes. It was a test query, not a scheduled job.
- Job cost today: about 21 DBU. Within the daily limit.
- Someone used calendar year where fiscal year was meant in a slide. Slide fixed. No rule change.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| returns_check | OK | 1 | 834,369 | 3.4 |
| priority_list | SKIPPED | 20 | 7,805,200 | 4.4 |
| dashboard_refresh | SKIPPED | 39 | 7,176,012 | 0.5 |
| express_kpis | OK | 40 | 8,885,648 | 3.5 |
| revenue_daily | OK | 33 | 641,784 | 3.3 |
