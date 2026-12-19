# Access requests, 2028-03-03

Attendees: Raj, Dana.

- Audit log review done. No unusual access this week.
- Dana asked for write access to the gold schema. Denied: read-only for analysts.
- Raj asked for read access to samples.tpch. Granted through the analysts group.
- Q from Dana: can we show top 10 nations? Yes, order by metric, ties by key.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dashboard_refresh | OK | 14 | 825,571 | 8.8 |
| dq_checks | OK | 38 | 5,512,935 | 3.1 |
| late_lines_report | RETRY OK | 39 | 5,012,048 | 2.0 |
| priority_list | SKIPPED | 24 | 1,162,350 | 8.7 |
