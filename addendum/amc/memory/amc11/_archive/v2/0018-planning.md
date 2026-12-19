# Planning, 2026-01-28

Attendees: Sofia, Mia.

- Idea: add a data dictionary page. Sofia will draft it.
- We will review the alerting thresholds next month.
- We may move the nightly job to 2 AM. To be discussed.
- Service principal for the dashboard was rotated. Old secret disabled.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dq_checks | OK | 26 | 2,071,419 | 0.5 |
| region_rollup | SKIPPED | 8 | 7,346,741 | 8.1 |
| orders_extract | RETRY OK | 23 | 2,334,943 | 1.1 |
| dashboard_refresh | OK | 40 | 7,667,744 | 4.9 |
| late_lines_report | OK | 25 | 7,295,831 | 1.5 |
