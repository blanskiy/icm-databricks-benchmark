# Run log, 2026-05-29

Attendees: Lee, Ana.

- Nightly revenue job ran in 22 minutes. 4952281 rows written. No errors.
- One query timed out at 22 minutes. It was a test query, not a scheduled job.
- The warehouse auto-stopped after 22 minutes idle, as configured.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- Row counts match the source for lineitem, orders and customer.
- Audit log review done. No unusual access this week.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| late_lines_report | OK | 30 | 2,434,544 | 3.1 |
| dashboard_refresh | OK | 13 | 8,394,232 | 4.8 |
| region_rollup | OK | 12 | 5,507,548 | 7.3 |
| orders_extract | OK | 25 | 2,643,120 | 4.4 |
| customer_sync | OK | 9 | 2,512,540 | 2.7 |
| returns_check | SKIPPED | 13 | 2,316,831 | 6.1 |
| revenue_daily | OK | 26 | 657,855 | 6.0 |
