# Access requests, 2027-11-01

Attendees: Tom, Omar.

- Tom asked for read access to samples.tpch. Granted through the analysts group.
- Service principal for the dashboard was rotated. Old secret disabled.
- Audit log review done. No unusual access this week.
- One query timed out at 39 minutes. It was a test query, not a scheduled job.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| revenue_daily | OK | 37 | 7,724,935 | 4.7 |
| orders_extract | SKIPPED | 12 | 6,797,368 | 9.2 |
| returns_check | OK | 16 | 113,459 | 1.8 |
| dq_checks | SKIPPED | 30 | 2,826,585 | 1.4 |
| region_rollup | SKIPPED | 6 | 1,495,792 | 5.2 |
| customer_sync | OK | 30 | 2,726,411 | 4.0 |
| priority_list | SKIPPED | 8 | 2,267,582 | 3.5 |
