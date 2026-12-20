# Planning, 2026-11-23

Attendees: Raj, Mia.

- Backlog grooming done. 6 items closed, 1 new.
- We will review the alerting thresholds next month.
- We may move the nightly job to 2 AM. To be discussed.
- Next quarter we want a forecast view. No dates yet.
- Idea: add a data dictionary page. Raj will draft it.
- Mia asked for write access to the gold schema. Denied: read-only for analysts.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| revenue_daily | RETRY OK | 28 | 6,960,331 | 8.5 |
| dashboard_refresh | RETRY OK | 22 | 2,776,798 | 2.0 |
| late_lines_report | OK | 24 | 8,493,029 | 8.5 |
| customer_sync | SKIPPED | 13 | 5,244,240 | 1.8 |
| returns_check | SKIPPED | 37 | 1,514,161 | 5.6 |
