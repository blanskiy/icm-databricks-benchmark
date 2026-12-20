# Run log, 2026-12-11

Attendees: Omar, Lee.

- Job cost today: about 17 DBU. Within the daily limit.
- Row counts match the source for lineitem, orders and customer.
- Nightly revenue job ran in 38 minutes. 5122944 rows written. No errors.
- The warehouse auto-stopped after 38 minutes idle, as configured.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- Idea: add a data dictionary page. Omar will draft it.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dashboard_refresh | OK | 25 | 4,825,246 | 1.2 |
| region_rollup | OK | 31 | 2,449,289 | 4.3 |
| late_lines_report | RETRY OK | 21 | 6,881,173 | 1.1 |
| dq_checks | OK | 38 | 6,758,753 | 0.4 |
| express_kpis | SKIPPED | 9 | 2,256,332 | 3.1 |
| returns_check | OK | 25 | 592,311 | 5.7 |
| revenue_daily | OK | 4 | 7,446,811 | 3.1 |
