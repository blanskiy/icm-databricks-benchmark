# Access requests, 2026-06-25

Attendees: Raj, Sofia.

- Service principal for the dashboard was rotated. Old secret disabled.
- Audit log review done. No unusual access this week.
- Raj asked for read access to samples.tpch. Granted through the analysts group.
- Sofia asked for write access to the gold schema. Denied: read-only for analysts.
- Q from Sofia: is the region the customer's or the supplier's? Customer's, per rules.md.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dashboard_refresh | OK | 37 | 6,477,139 | 5.9 |
| returns_check | OK | 18 | 1,283,306 | 4.0 |
| region_rollup | OK | 9 | 4,106,924 | 3.3 |
| late_lines_report | OK | 32 | 3,581,253 | 2.6 |
| customer_sync | RETRY OK | 4 | 1,397,488 | 7.0 |
