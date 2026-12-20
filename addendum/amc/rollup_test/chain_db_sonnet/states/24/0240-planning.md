# Planning, 2026-12-04

Attendees: Tom, Dana.

- Backlog grooming done. 2 items closed, 4 new.
- We will review the alerting thresholds next month.
- We may move the nightly job to 2 AM. To be discussed.
- Idea: add a data dictionary page. Tom will draft it.
- Finance asked for a one-time report with 3 decimals for an audit sample. The normal rounding rule does not change.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| orders_extract | SKIPPED | 31 | 616,131 | 2.6 |
| revenue_daily | OK | 20 | 5,633,714 | 3.7 |
| dashboard_refresh | OK | 26 | 2,169,165 | 4.6 |
| express_kpis | OK | 39 | 8,747,027 | 0.5 |
| region_rollup | RETRY OK | 38 | 3,921,231 | 5.3 |
| late_lines_report | RETRY OK | 8 | 6,048,770 | 4.6 |
