# Planning, 2027-05-05

Attendees: Dana, Ken.

- We may move the nightly job to 2 AM. To be discussed.
- We will review the alerting thresholds next month.
- Idea: add a data dictionary page. Dana will draft it.
- Q from Ken: can we show top 10 nations? Yes, order by metric, ties by key.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| region_rollup | OK | 20 | 5,089,786 | 0.8 |
| revenue_daily | OK | 39 | 1,716,341 | 1.3 |
| late_lines_report | OK | 20 | 5,353,988 | 6.3 |
| express_kpis | OK | 15 | 1,570,545 | 2.7 |
| customer_sync | OK | 34 | 1,637,218 | 6.3 |
| priority_list | RETRY OK | 5 | 2,607,689 | 9.1 |
