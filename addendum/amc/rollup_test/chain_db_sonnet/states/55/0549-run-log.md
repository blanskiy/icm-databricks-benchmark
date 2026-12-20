# Run log, 2028-02-10

Attendees: Dana, Tom.

- Data quality check passed: no null ship dates, no negative prices.
- Row counts match the source for lineitem, orders and customer.
- The warehouse auto-stopped after 20 minutes idle, as configured.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- Dana asked about the new laptop policy. Not our topic; sent to IT.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| region_rollup | OK | 15 | 4,849,820 | 8.3 |
| customer_sync | SKIPPED | 38 | 2,134,860 | 7.5 |
| dq_checks | OK | 8 | 2,332,467 | 7.2 |
| orders_extract | OK | 6 | 4,575,070 | 3.0 |
| revenue_daily | OK | 4 | 1,117,423 | 1.2 |
| late_lines_report | OK | 24 | 1,563,307 | 4.4 |
| dashboard_refresh | RETRY OK | 20 | 1,330,814 | 4.8 |
