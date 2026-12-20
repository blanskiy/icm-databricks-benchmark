# Access requests, 2026-05-20

Attendees: Sofia, Dana.

- Service principal for the dashboard was rotated. Old secret disabled.
- Dana asked for write access to the gold schema. Denied: read-only for analysts.
- Sofia asked for read access to samples.tpch. Granted through the analysts group.
- Someone used calendar year where fiscal year was meant in a slide. Slide fixed. No rule change.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| revenue_daily | SKIPPED | 40 | 2,918,256 | 8.5 |
| late_lines_report | RETRY OK | 26 | 1,849,296 | 5.9 |
| dashboard_refresh | OK | 32 | 1,734,592 | 3.3 |
| express_kpis | RETRY OK | 25 | 4,680,461 | 5.3 |
