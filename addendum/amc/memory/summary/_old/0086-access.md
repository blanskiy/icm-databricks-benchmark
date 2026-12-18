# Access requests, 2026-05-04

Attendees: Mia, Raj.

- Raj asked for write access to the gold schema. Denied: read-only for analysts.
- Mia asked for read access to samples.tpch. Granted through the analysts group.
- Service principal for the dashboard was rotated. Old secret disabled.
- Audit log review done. No unusual access this week.
- Finance asked for a one-time report with 3 decimals for an audit sample. The normal rounding rule does not change.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| revenue_daily | OK | 17 | 3,440,541 | 8.3 |
| customer_sync | OK | 23 | 2,272,633 | 6.7 |
| returns_check | SKIPPED | 3 | 8,967,190 | 5.3 |
| orders_extract | OK | 20 | 1,471,341 | 0.2 |
| dq_checks | OK | 40 | 2,751,462 | 5.9 |
| express_kpis | OK | 21 | 6,291,901 | 2.1 |
