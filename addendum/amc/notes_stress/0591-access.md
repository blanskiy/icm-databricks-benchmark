# Access requests, 2028-04-10

Attendees: Mia, Lee.

- Service principal for the dashboard was rotated. Old secret disabled.
- Mia asked for read access to samples.tpch. Granted through the analysts group.
- Lee asked for write access to the gold schema. Denied: read-only for analysts.
- Audit log review done. No unusual access this week.
- Reminder: tag every query in the shared folder with an owner.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| orders_extract | RETRY OK | 27 | 1,724,230 | 3.0 |
| late_lines_report | SKIPPED | 9 | 6,803,086 | 8.6 |
| returns_check | OK | 26 | 6,984,964 | 1.8 |
| express_kpis | SKIPPED | 32 | 7,187,911 | 6.9 |
| region_rollup | OK | 21 | 5,161,769 | 1.0 |
