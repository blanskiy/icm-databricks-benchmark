# Planning, 2026-03-19

Attendees: Raj, Priya.

- Next quarter we want a forecast view. No dates yet.
- We may move the nightly job to 2 AM. To be discussed.
- Idea: add a data dictionary page. Raj will draft it.
- Nightly revenue job ran in 45 minutes. 5096614 rows written. No errors.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| priority_list | OK | 5 | 290,612 | 1.6 |
| region_rollup | OK | 25 | 3,553,485 | 8.3 |
| late_lines_report | OK | 15 | 6,366,984 | 5.7 |
| dq_checks | OK | 15 | 2,274,535 | 9.2 |
| dashboard_refresh | OK | 2 | 6,743,300 | 6.3 |
| orders_extract | RETRY OK | 6 | 1,336,196 | 0.2 |
| customer_sync | OK | 33 | 4,073,251 | 9.2 |
