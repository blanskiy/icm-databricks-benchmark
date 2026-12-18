# Access requests, 2026-07-02

Attendees: Sofia, Omar.

- Service principal for the dashboard was rotated. Old secret disabled.
- Audit log review done. No unusual access this week.
- Sofia asked for read access to samples.tpch. Granted through the analysts group.
- Omar asked for write access to the gold schema. Denied: read-only for analysts.
- Sofia is working on the regional dashboard layout.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| region_rollup | OK | 16 | 1,061,761 | 1.3 |
| express_kpis | RETRY OK | 25 | 2,106,410 | 5.8 |
| dq_checks | SKIPPED | 31 | 1,429,584 | 2.4 |
| dashboard_refresh | OK | 18 | 6,054,889 | 7.9 |
