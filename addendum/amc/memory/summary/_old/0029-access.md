# Access requests, 2026-02-12

Attendees: Tom, Priya.

- Service principal for the dashboard was rotated. Old secret disabled.
- Priya asked for write access to the gold schema. Denied: read-only for analysts.
- Audit log review done. No unusual access this week.
- Tom asked for read access to samples.tpch. Granted through the analysts group.
- We agreed to keep standups to 15 minutes.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| region_rollup | OK | 2 | 432,773 | 8.8 |
| revenue_daily | OK | 28 | 1,018,639 | 2.0 |
| orders_extract | SKIPPED | 14 | 8,468,037 | 5.3 |
| dq_checks | OK | 34 | 4,901,417 | 4.6 |
| priority_list | OK | 8 | 8,553,673 | 0.4 |
| express_kpis | OK | 20 | 4,889,985 | 8.6 |
