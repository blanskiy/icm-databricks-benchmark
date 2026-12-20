# Access requests, 2026-11-10

Attendees: Omar, Tom.

- Audit log review done. No unusual access this week.
- Service principal for the dashboard was rotated. Old secret disabled.
- Tom asked for write access to the gold schema. Denied: read-only for analysts.
- Omar asked for read access to samples.tpch. Granted through the analysts group.
- We may move the nightly job to 2 AM. To be discussed.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| late_lines_report | RETRY OK | 2 | 4,998,185 | 4.9 |
| returns_check | OK | 34 | 6,167,025 | 9.2 |
| orders_extract | OK | 16 | 1,772,116 | 1.4 |
| region_rollup | RETRY OK | 27 | 1,249,595 | 1.0 |
| priority_list | RETRY OK | 28 | 3,802,313 | 2.4 |
| dq_checks | RETRY OK | 10 | 1,621,693 | 5.5 |
| revenue_daily | OK | 12 | 7,819,920 | 7.7 |
