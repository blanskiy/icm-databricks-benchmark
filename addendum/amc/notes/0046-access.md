# Access requests, 2026-03-09

Attendees: Dana, Ana.

- Ana asked for write access to the gold schema. Denied: read-only for analysts.
- Service principal for the dashboard was rotated. Old secret disabled.
- Audit log review done. No unusual access this week.
- Dana asked for read access to samples.tpch. Granted through the analysts group.
- The warehouse auto-stopped after 46 minutes idle, as configured.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| priority_list | RETRY OK | 30 | 5,109,090 | 1.2 |
| late_lines_report | SKIPPED | 16 | 2,378,591 | 1.1 |
| revenue_daily | OK | 9 | 6,905,892 | 0.9 |
| express_kpis | SKIPPED | 13 | 8,521,449 | 7.4 |
