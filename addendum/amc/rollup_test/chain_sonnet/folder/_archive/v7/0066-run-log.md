# Run log, 2026-04-06

Attendees: Sofia, Dana.

- The warehouse auto-stopped after 19 minutes idle, as configured.
- Row counts match the source for lineitem, orders and customer.
- One query timed out at 19 minutes. It was a test query, not a scheduled job.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- The demo for the sales team moved to next Tuesday.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| returns_check | OK | 15 | 7,496,035 | 0.8 |
| revenue_daily | RETRY OK | 22 | 1,511,417 | 2.7 |
| orders_extract | OK | 17 | 5,869,207 | 8.5 |
| region_rollup | SKIPPED | 20 | 7,316,722 | 5.2 |
| customer_sync | RETRY OK | 39 | 4,160,635 | 6.1 |
| dashboard_refresh | SKIPPED | 39 | 8,729,557 | 1.5 |
