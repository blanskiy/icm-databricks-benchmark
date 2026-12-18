# Access requests, 2026-07-06

Attendees: Dana, Sofia.

- Service principal for the dashboard was rotated. Old secret disabled.
- Audit log review done. No unusual access this week.
- Dana asked for read access to samples.tpch. Granted through the analysts group.
- Sofia asked for write access to the gold schema. Denied: read-only for analysts.
- We will review the alerting thresholds next month.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| region_rollup | OK | 10 | 8,004,294 | 4.5 |
| orders_extract | OK | 39 | 5,649,264 | 8.0 |
| customer_sync | OK | 24 | 8,801,750 | 4.4 |
| late_lines_report | OK | 39 | 7,871,978 | 5.1 |
| dashboard_refresh | SKIPPED | 40 | 3,770,768 | 7.2 |
| revenue_daily | OK | 22 | 7,016,076 | 0.9 |
