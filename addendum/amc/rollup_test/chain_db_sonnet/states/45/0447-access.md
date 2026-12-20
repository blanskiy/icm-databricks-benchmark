# Access requests, 2027-09-21

Attendees: Ana, Priya.

- Ana asked for read access to samples.tpch. Granted through the analysts group.
- Audit log review done. No unusual access this week.
- Priya asked for write access to the gold schema. Denied: read-only for analysts.
- Nightly revenue job ran in 29 minutes. 854234 rows written. No errors.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| region_rollup | OK | 40 | 7,262,396 | 3.0 |
| express_kpis | OK | 23 | 2,956,382 | 0.7 |
| returns_check | OK | 22 | 5,967,109 | 7.4 |
| dq_checks | SKIPPED | 26 | 2,000,320 | 1.9 |
| priority_list | RETRY OK | 12 | 2,207,718 | 1.1 |
| customer_sync | OK | 28 | 3,772,012 | 7.9 |
