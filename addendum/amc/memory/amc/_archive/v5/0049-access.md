# Access requests, 2026-03-12

Attendees: Ana, Tom.

- Tom asked for write access to the gold schema. Denied: read-only for analysts.
- Service principal for the dashboard was rotated. Old secret disabled.
- Audit log review done. No unusual access this week.
- Finance asked for a one-time report with 3 decimals for an audit sample. The normal rounding rule does not change.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dq_checks | OK | 19 | 6,126,012 | 6.1 |
| priority_list | OK | 34 | 3,607,633 | 4.9 |
| express_kpis | OK | 8 | 5,754,738 | 2.1 |
| revenue_daily | OK | 40 | 8,094,940 | 6.3 |
| region_rollup | SKIPPED | 23 | 3,655,718 | 6.8 |
| late_lines_report | SKIPPED | 2 | 1,931,595 | 2.8 |
| dashboard_refresh | RETRY OK | 5 | 3,625,962 | 8.8 |
