# Access requests, 2027-02-15

Attendees: Dana, Omar.

- Service principal for the dashboard was rotated. Old secret disabled.
- Omar asked for write access to the gold schema. Denied: read-only for analysts.
- Audit log review done. No unusual access this week.
- Dana asked for read access to samples.tpch. Granted through the analysts group.
- Sales asked if SHIP could count as express. No decision. Keep the current rule.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dashboard_refresh | OK | 6 | 1,708,639 | 2.0 |
| returns_check | OK | 10 | 3,665,966 | 3.2 |
| orders_extract | SKIPPED | 2 | 5,481,589 | 5.7 |
| dq_checks | OK | 10 | 8,707,461 | 1.5 |
