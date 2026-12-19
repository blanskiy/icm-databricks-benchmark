# Access requests, 2026-06-04

Attendees: Lee, Priya.

- Priya asked for write access to the gold schema. Denied: read-only for analysts.
- Service principal for the dashboard was rotated. Old secret disabled.
- Lee asked for read access to samples.tpch. Granted through the analysts group.
- We may move the nightly job to 2 AM. To be discussed.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| late_lines_report | OK | 32 | 384,554 | 8.7 |
| revenue_daily | SKIPPED | 7 | 7,996,697 | 5.1 |
| express_kpis | RETRY OK | 26 | 5,370,584 | 8.0 |
| customer_sync | OK | 12 | 4,735,045 | 1.3 |
| priority_list | SKIPPED | 15 | 1,826,813 | 8.0 |
| dq_checks | RETRY OK | 26 | 5,790,834 | 4.0 |
