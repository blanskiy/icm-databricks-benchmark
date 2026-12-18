# Run log, 2026-03-02

Attendees: Raj, Tom.

- The warehouse auto-stopped after 41 minutes idle, as configured.
- Nightly revenue job ran in 41 minutes. 5005122 rows written. No errors.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- Service principal for the dashboard was rotated. Old secret disabled.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dq_checks | OK | 39 | 2,003,409 | 5.7 |
| dashboard_refresh | SKIPPED | 21 | 8,690,401 | 6.2 |
| express_kpis | RETRY OK | 16 | 8,851,169 | 7.8 |
| region_rollup | SKIPPED | 29 | 8,276,868 | 1.8 |
| revenue_daily | OK | 21 | 6,538,566 | 5.2 |
| late_lines_report | SKIPPED | 29 | 4,339,424 | 4.2 |
| orders_extract | SKIPPED | 35 | 1,421,237 | 9.4 |
