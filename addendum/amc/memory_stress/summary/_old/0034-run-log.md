# Run log, 2026-02-19

Attendees: Dana, Ken.

- Data quality check passed: no null ship dates, no negative prices.
- The warehouse auto-stopped after 3 minutes idle, as configured.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- Nightly revenue job ran in 3 minutes. 2184116 rows written. No errors.
- Service principal for the dashboard was rotated. Old secret disabled.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dashboard_refresh | RETRY OK | 40 | 6,090,035 | 7.1 |
| orders_extract | SKIPPED | 31 | 8,754,577 | 5.8 |
| customer_sync | OK | 10 | 5,351,157 | 6.8 |
| late_lines_report | SKIPPED | 40 | 8,112,924 | 2.0 |
| priority_list | OK | 10 | 7,229,323 | 2.7 |
