# Access requests, 2027-12-16

Attendees: Ana, Raj.

- Service principal for the dashboard was rotated. Old secret disabled.
- Audit log review done. No unusual access this week.
- Raj asked for write access to the gold schema. Denied: read-only for analysts.
- Ana asked for read access to samples.tpch. Granted through the analysts group.
- Row counts match the source for lineitem, orders and customer.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| late_lines_report | RETRY OK | 18 | 6,551,647 | 9.0 |
| region_rollup | SKIPPED | 25 | 2,750,792 | 4.6 |
| returns_check | RETRY OK | 17 | 914,211 | 2.5 |
| dq_checks | OK | 12 | 8,679,916 | 7.1 |
| orders_extract | OK | 13 | 6,446,192 | 3.7 |
| priority_list | OK | 40 | 3,443,869 | 1.3 |
| express_kpis | OK | 36 | 3,973,624 | 6.8 |
