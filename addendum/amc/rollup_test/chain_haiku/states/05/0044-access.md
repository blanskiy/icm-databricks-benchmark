# Access requests, 2026-03-05

Attendees: Mia, Dana.

- Dana asked for write access to the gold schema. Denied: read-only for analysts.
- Mia asked for read access to samples.tpch. Granted through the analysts group.
- Audit log review done. No unusual access this week.
- We will review the alerting thresholds next month.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| express_kpis | OK | 38 | 7,236,220 | 5.7 |
| priority_list | SKIPPED | 1 | 1,395,388 | 7.2 |
| revenue_daily | SKIPPED | 39 | 4,249,272 | 2.1 |
| dashboard_refresh | RETRY OK | 15 | 8,961,137 | 5.8 |
| late_lines_report | RETRY OK | 35 | 507,982 | 5.8 |
