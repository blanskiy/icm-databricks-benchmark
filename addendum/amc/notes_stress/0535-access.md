# Access requests, 2028-01-21

Attendees: Ana, Sofia.

- Sofia asked for write access to the gold schema. Denied: read-only for analysts.
- Audit log review done. No unusual access this week.
- Ana asked for read access to samples.tpch. Granted through the analysts group.
- Service principal for the dashboard was rotated. Old secret disabled.
- Someone used calendar year where fiscal year was meant in a slide. Slide fixed. No rule change.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| revenue_daily | SKIPPED | 4 | 1,151,544 | 8.2 |
| orders_extract | OK | 4 | 5,532,371 | 8.6 |
| priority_list | OK | 32 | 6,411,331 | 8.4 |
| late_lines_report | OK | 1 | 7,698,798 | 7.7 |
| region_rollup | OK | 33 | 1,653,274 | 4.7 |
| returns_check | OK | 29 | 8,206,609 | 5.2 |
