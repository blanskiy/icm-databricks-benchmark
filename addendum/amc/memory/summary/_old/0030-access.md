# Access requests, 2026-02-13

Attendees: Priya, Tom.

- Audit log review done. No unusual access this week.
- Tom asked for write access to the gold schema. Denied: read-only for analysts.
- Priya asked for read access to samples.tpch. Granted through the analysts group.
- Service principal for the dashboard was rotated. Old secret disabled.
- Q from Priya: what does AOV mean? Answered with the definition in metrics.md.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| region_rollup | OK | 12 | 6,803,796 | 5.3 |
| returns_check | OK | 25 | 1,330,080 | 1.0 |
| dashboard_refresh | OK | 5 | 7,987,300 | 7.7 |
| priority_list | RETRY OK | 34 | 6,344,068 | 6.2 |
