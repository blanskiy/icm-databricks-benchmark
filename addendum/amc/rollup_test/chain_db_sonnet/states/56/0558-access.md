# Access requests, 2028-02-23

Attendees: Ana, Sofia.

- Ana asked for read access to samples.tpch. Granted through the analysts group.
- Service principal for the dashboard was rotated. Old secret disabled.
- Sofia asked for write access to the gold schema. Denied: read-only for analysts.
- Q from Ana: what does AOV mean? Answered with the definition in metrics.md.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| late_lines_report | SKIPPED | 29 | 2,464,654 | 6.5 |
| region_rollup | RETRY OK | 9 | 4,860,067 | 2.8 |
| dashboard_refresh | RETRY OK | 21 | 858,074 | 1.0 |
| priority_list | OK | 36 | 4,514,689 | 0.9 |
| express_kpis | OK | 18 | 3,727,329 | 4.1 |
