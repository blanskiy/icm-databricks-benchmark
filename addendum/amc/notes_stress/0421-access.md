# Access requests, 2027-08-16

Attendees: Omar, Sofia.

- Service principal for the dashboard was rotated. Old secret disabled.
- Omar asked for read access to samples.tpch. Granted through the analysts group.
- Audit log review done. No unusual access this week.
- Sofia asked for write access to the gold schema. Denied: read-only for analysts.
- Nightly revenue job ran in 40 minutes. 2173865 rows written. No errors.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| orders_extract | OK | 28 | 1,479,844 | 1.7 |
| customer_sync | OK | 27 | 1,351,861 | 2.6 |
| dq_checks | OK | 25 | 3,917,273 | 1.7 |
| dashboard_refresh | RETRY OK | 1 | 5,259,732 | 4.4 |
| express_kpis | SKIPPED | 34 | 978,591 | 2.5 |
