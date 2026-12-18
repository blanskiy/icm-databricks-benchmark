# Planning, 2027-08-02

Attendees: Lee, Omar.

- Backlog grooming done. 7 items closed, 1 new.
- We may move the nightly job to 2 AM. To be discussed.
- Next quarter we want a forecast view. No dates yet.
- Idea: add a data dictionary page. Lee will draft it.
- We will review the alerting thresholds next month.
- The warehouse auto-stopped after 15 minutes idle, as configured.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| late_lines_report | RETRY OK | 11 | 6,247,729 | 8.5 |
| express_kpis | OK | 19 | 4,003,975 | 3.3 |
| dashboard_refresh | OK | 33 | 7,146,469 | 5.2 |
| region_rollup | RETRY OK | 38 | 2,433,010 | 6.9 |
| returns_check | OK | 13 | 8,445,362 | 1.4 |
| priority_list | OK | 1 | 176,111 | 3.8 |
| orders_extract | OK | 19 | 463,020 | 7.0 |
