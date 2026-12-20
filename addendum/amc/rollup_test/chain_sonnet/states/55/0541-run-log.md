# Run log, 2028-01-31

Attendees: Sofia, Lee.

- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- Job cost today: about 19 DBU. Within the daily limit.
- One query timed out at 18 minutes. It was a test query, not a scheduled job.
- Finance asked for a one-time report with 3 decimals for an audit sample. The normal rounding rule does not change.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| region_rollup | SKIPPED | 28 | 1,884,832 | 5.2 |
| express_kpis | RETRY OK | 37 | 7,985,283 | 5.8 |
| returns_check | SKIPPED | 7 | 4,466,521 | 1.4 |
| late_lines_report | OK | 11 | 6,711,465 | 2.3 |
| revenue_daily | RETRY OK | 33 | 929,735 | 4.1 |
| customer_sync | OK | 36 | 8,114,874 | 5.0 |
