# Planning, 2027-09-01

Attendees: Tom, Sofia.

- Backlog grooming done. 9 items closed, 2 new.
- We will review the alerting thresholds next month.
- We may move the nightly job to 2 AM. To be discussed.
- Idea: add a data dictionary page. Tom will draft it.
- One query timed out at 40 minutes. It was a test query, not a scheduled job.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| region_rollup | RETRY OK | 16 | 8,495,080 | 8.4 |
| orders_extract | RETRY OK | 3 | 3,362,565 | 1.0 |
| returns_check | OK | 26 | 7,962,499 | 4.5 |
| customer_sync | OK | 7 | 7,915,405 | 6.3 |
| priority_list | OK | 29 | 4,154,521 | 5.2 |
