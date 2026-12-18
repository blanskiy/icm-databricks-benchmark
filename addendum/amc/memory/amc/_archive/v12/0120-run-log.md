# Run log, 2026-06-19

Attendees: Lee, Sofia.

- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- Data quality check passed: no null ship dates, no negative prices.
- The warehouse auto-stopped after 25 minutes idle, as configured.
- Row counts match the source for lineitem, orders and customer.
- One query timed out at 25 minutes. It was a test query, not a scheduled job.
- Someone used calendar year where fiscal year was meant in a slide. Slide fixed. No rule change.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| express_kpis | OK | 9 | 3,979,008 | 0.5 |
| returns_check | OK | 6 | 2,510,752 | 3.0 |
| dashboard_refresh | SKIPPED | 3 | 6,244,713 | 8.5 |
| revenue_daily | OK | 25 | 6,679,130 | 4.2 |
| region_rollup | OK | 29 | 1,849,339 | 3.3 |
