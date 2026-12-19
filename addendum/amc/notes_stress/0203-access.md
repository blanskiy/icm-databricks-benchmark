# Access requests, 2026-10-14

Attendees: Omar, Tom.

- Omar asked for read access to samples.tpch. Granted through the analysts group.
- Tom asked for write access to the gold schema. Denied: read-only for analysts.
- Audit log review done. No unusual access this week.
- Service principal for the dashboard was rotated. Old secret disabled.
- Next quarter we want a forecast view. No dates yet.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| region_rollup | OK | 11 | 3,151,731 | 4.8 |
| priority_list | SKIPPED | 1 | 975,975 | 0.4 |
| revenue_daily | RETRY OK | 29 | 8,344,931 | 1.3 |
| customer_sync | RETRY OK | 23 | 2,295,427 | 8.6 |
