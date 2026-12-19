# Access requests, 2028-03-02

Attendees: Omar, Sofia.

- Audit log review done. No unusual access this week.
- Service principal for the dashboard was rotated. Old secret disabled.
- Omar asked for read access to samples.tpch. Granted through the analysts group.
- Sofia asked for write access to the gold schema. Denied: read-only for analysts.
- Backlog grooming done. 2 items closed, 2 new.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| customer_sync | OK | 5 | 3,777,182 | 1.4 |
| dq_checks | SKIPPED | 13 | 1,513,106 | 0.8 |
| revenue_daily | SKIPPED | 37 | 3,303,366 | 4.5 |
| priority_list | OK | 15 | 8,098,018 | 3.1 |
| dashboard_refresh | OK | 15 | 6,794,898 | 5.7 |
| express_kpis | SKIPPED | 24 | 1,886,075 | 0.8 |
| orders_extract | OK | 40 | 4,846,199 | 1.4 |
