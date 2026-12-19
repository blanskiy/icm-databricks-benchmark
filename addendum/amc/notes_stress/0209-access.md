# Access requests, 2026-10-22

Attendees: Ken, Lee.

- Lee asked for write access to the gold schema. Denied: read-only for analysts.
- Ken asked for read access to samples.tpch. Granted through the analysts group.
- Audit log review done. No unusual access this week.
- Service principal for the dashboard was rotated. Old secret disabled.
- Row counts match the source for lineitem, orders and customer.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| express_kpis | OK | 17 | 1,054,032 | 4.3 |
| priority_list | OK | 17 | 4,645 | 4.1 |
| region_rollup | OK | 22 | 2,753,320 | 7.7 |
| revenue_daily | OK | 19 | 928,495 | 2.9 |
| returns_check | OK | 6 | 3,947,287 | 8.4 |
| customer_sync | OK | 14 | 4,132,144 | 6.6 |
