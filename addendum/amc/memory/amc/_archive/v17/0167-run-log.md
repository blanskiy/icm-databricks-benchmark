# Run log, 2026-08-25

Attendees: Sofia, Lee.

- The warehouse auto-stopped after 29 minutes idle, as configured.
- Nightly revenue job ran in 29 minutes. 5525476 rows written. No errors.
- Row counts match the source for lineitem, orders and customer.
- Q from Sofia: why do two dashboards differ? One used ship date, one order date. Explained.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| express_kpis | OK | 23 | 1,164,196 | 7.4 |
| customer_sync | RETRY OK | 26 | 1,442,467 | 4.2 |
| dashboard_refresh | OK | 11 | 3,716,055 | 1.7 |
| returns_check | OK | 32 | 4,692,012 | 3.0 |
| region_rollup | OK | 5 | 4,652,346 | 6.5 |
