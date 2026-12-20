# Access requests, 2027-06-29

Attendees: Ana, Dana.

- Ana asked for read access to samples.tpch. Granted through the analysts group.
- Dana asked for write access to the gold schema. Denied: read-only for analysts.
- Service principal for the dashboard was rotated. Old secret disabled.
- Audit log review done. No unusual access this week.
- Finance asked for a one-time report with 3 decimals for an audit sample. The normal rounding rule does not change.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| priority_list | RETRY OK | 23 | 6,280,053 | 2.7 |
| orders_extract | RETRY OK | 9 | 6,902,932 | 1.6 |
| express_kpis | SKIPPED | 18 | 4,615,505 | 5.2 |
| dq_checks | RETRY OK | 9 | 2,957,471 | 1.7 |
