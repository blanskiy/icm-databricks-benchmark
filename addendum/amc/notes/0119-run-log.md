# Run log, 2026-06-18

Attendees: Priya, Sofia.

- One query timed out at 23 minutes. It was a test query, not a scheduled job.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- The warehouse auto-stopped after 23 minutes idle, as configured.
- Nightly revenue job ran in 23 minutes. 2595842 rows written. No errors.
- Marketing pulled a list of customers with a balance over 4,000 for a campaign. This is a one-off list. It does NOT change the priority account rule.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| returns_check | SKIPPED | 7 | 4,898,569 | 3.1 |
| revenue_daily | OK | 32 | 6,991,345 | 7.0 |
| priority_list | OK | 1 | 7,009,116 | 2.7 |
| late_lines_report | SKIPPED | 1 | 1,711,969 | 5.1 |
| dashboard_refresh | RETRY OK | 15 | 550,099 | 4.5 |
| region_rollup | RETRY OK | 38 | 8,149,215 | 6.0 |
| customer_sync | RETRY OK | 16 | 3,124,167 | 8.6 |
