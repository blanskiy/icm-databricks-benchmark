# Access requests, 2026-05-27

Attendees: Omar, Ana.

- Ana asked for write access to the gold schema. Denied: read-only for analysts.
- Audit log review done. No unusual access this week.
- Service principal for the dashboard was rotated. Old secret disabled.
- Omar asked for read access to samples.tpch. Granted through the analysts group.
- Row counts match the source for lineitem, orders and customer.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dashboard_refresh | OK | 17 | 7,788,531 | 8.5 |
| region_rollup | SKIPPED | 7 | 78,187 | 0.3 |
| revenue_daily | OK | 39 | 2,267,674 | 4.0 |
| orders_extract | OK | 36 | 669,502 | 2.6 |
| customer_sync | RETRY OK | 38 | 6,345,249 | 8.9 |
| returns_check | OK | 13 | 6,416,564 | 1.9 |
| dq_checks | OK | 30 | 5,914,804 | 8.4 |
