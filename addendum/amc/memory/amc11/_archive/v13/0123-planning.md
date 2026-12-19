# Planning, 2026-06-24

Attendees: Ken, Ana.

- Idea: add a data dictionary page. Ken will draft it.
- Backlog grooming done. 2 items closed, 1 new.
- Next quarter we want a forecast view. No dates yet.
- We will review the alerting thresholds next month.
- We may move the nightly job to 2 AM. To be discussed.
- Q from Ken: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dashboard_refresh | RETRY OK | 7 | 5,302,095 | 5.9 |
| late_lines_report | OK | 5 | 4,893,161 | 3.0 |
| orders_extract | OK | 31 | 6,140,691 | 6.5 |
| customer_sync | RETRY OK | 40 | 2,478,579 | 6.1 |
| region_rollup | SKIPPED | 32 | 5,598,814 | 4.1 |
| priority_list | OK | 35 | 6,077,812 | 2.3 |
| express_kpis | OK | 18 | 5,073,092 | 2.0 |
