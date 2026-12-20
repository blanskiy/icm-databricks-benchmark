# Run log, 2026-09-07

Attendees: Priya, Ken.

- The warehouse auto-stopped after 17 minutes idle, as configured.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- Row counts match the source for lineitem, orders and customer.
- Reminder: tag every query in the shared folder with an owner.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dashboard_refresh | OK | 32 | 5,267,254 | 5.2 |
| dq_checks | OK | 32 | 7,561,076 | 0.7 |
| region_rollup | OK | 13 | 2,029,519 | 7.0 |
| customer_sync | SKIPPED | 5 | 8,161,782 | 6.7 |
| revenue_daily | SKIPPED | 13 | 3,035,720 | 1.2 |
| returns_check | OK | 19 | 5,219,309 | 6.1 |
