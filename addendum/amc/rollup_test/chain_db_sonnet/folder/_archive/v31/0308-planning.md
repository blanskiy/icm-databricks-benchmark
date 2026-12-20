# Planning, 2027-03-10

Attendees: Dana, Ken.

- Backlog grooming done. 4 items closed, 5 new.
- We will review the alerting thresholds next month.
- Next quarter we want a forecast view. No dates yet.
- We may move the nightly job to 2 AM. To be discussed.
- Idea: add a data dictionary page. Dana will draft it.
- Reminder: tag every query in the shared folder with an owner.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| orders_extract | OK | 34 | 7,683,587 | 0.8 |
| priority_list | OK | 37 | 1,147,075 | 3.2 |
| revenue_daily | OK | 11 | 7,919,779 | 7.5 |
| late_lines_report | OK | 39 | 5,311,963 | 0.7 |
| dashboard_refresh | RETRY OK | 35 | 3,052,186 | 5.5 |
| customer_sync | SKIPPED | 14 | 1,916,007 | 4.9 |
| region_rollup | OK | 38 | 2,807,698 | 8.1 |
