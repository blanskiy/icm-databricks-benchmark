# Planning, 2026-02-09

Attendees: Raj, Mia.

- We may move the nightly job to 2 AM. To be discussed.
- We will review the alerting thresholds next month.
- Idea: add a data dictionary page. Raj will draft it.
- Next quarter we want a forecast view. No dates yet.
- Backlog grooming done. 3 items closed, 3 new.
- One query timed out at 3 minutes. It was a test query, not a scheduled job.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| revenue_daily | OK | 31 | 6,390,720 | 7.6 |
| priority_list | RETRY OK | 37 | 8,919,489 | 3.2 |
| late_lines_report | RETRY OK | 2 | 3,815,302 | 7.0 |
| region_rollup | OK | 21 | 2,773,926 | 6.0 |
| customer_sync | OK | 5 | 5,315,491 | 4.7 |
