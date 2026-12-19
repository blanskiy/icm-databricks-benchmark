# Run log, 2026-12-21

Attendees: Mia, Ana.

- The warehouse auto-stopped after 42 minutes idle, as configured.
- Row counts match the source for lineitem, orders and customer.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- Ana asked for write access to the gold schema. Denied: read-only for analysts.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dq_checks | RETRY OK | 12 | 6,784,083 | 5.9 |
| late_lines_report | SKIPPED | 36 | 120,805 | 6.9 |
| orders_extract | OK | 13 | 4,434,183 | 8.4 |
| customer_sync | RETRY OK | 13 | 5,368,432 | 0.4 |
| region_rollup | OK | 3 | 4,326,417 | 8.3 |
| express_kpis | OK | 14 | 6,939,298 | 1.2 |
