# Run log, 2026-05-22

Attendees: Ana, Ken.

- The warehouse auto-stopped after 18 minutes idle, as configured.
- Data quality check passed: no null ship dates, no negative prices.
- Nightly revenue job ran in 18 minutes. 5802891 rows written. No errors.
- Row counts match the source for lineitem, orders and customer.
- Q from Ana: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| customer_sync | SKIPPED | 40 | 7,678,716 | 6.4 |
| priority_list | OK | 30 | 1,765,391 | 2.5 |
| returns_check | OK | 8 | 7,279,187 | 4.3 |
| dq_checks | OK | 27 | 4,452,959 | 2.9 |
| late_lines_report | RETRY OK | 23 | 8,318,081 | 6.3 |
| dashboard_refresh | OK | 35 | 2,340,492 | 7.7 |
| revenue_daily | OK | 4 | 4,966,762 | 5.3 |
