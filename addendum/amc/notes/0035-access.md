# Access requests, 2026-02-20

Attendees: Omar, Raj.

- Audit log review done. No unusual access this week.
- Raj asked for write access to the gold schema. Denied: read-only for analysts.
- Service principal for the dashboard was rotated. Old secret disabled.
- Omar asked for read access to samples.tpch. Granted through the analysts group.
- Finance asked for a one-time report with 3 decimals for an audit sample. The normal rounding rule does not change.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| region_rollup | RETRY OK | 36 | 107,534 | 3.9 |
| express_kpis | OK | 39 | 6,525,191 | 5.9 |
| returns_check | OK | 29 | 6,712,366 | 9.5 |
| dashboard_refresh | RETRY OK | 3 | 4,780,771 | 5.0 |
