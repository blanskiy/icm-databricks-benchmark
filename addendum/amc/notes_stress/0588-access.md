# Access requests, 2028-04-05

Attendees: Ana, Priya.

- Audit log review done. No unusual access this week.
- Priya asked for write access to the gold schema. Denied: read-only for analysts.
- Ana asked for read access to samples.tpch. Granted through the analysts group.
- The warehouse auto-stopped after 33 minutes idle, as configured.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| region_rollup | OK | 23 | 4,247,111 | 5.1 |
| returns_check | SKIPPED | 32 | 8,348,239 | 2.8 |
| late_lines_report | OK | 1 | 2,570,226 | 4.7 |
| priority_list | OK | 1 | 4,687,744 | 7.8 |
| revenue_daily | OK | 21 | 1,442,286 | 5.6 |
