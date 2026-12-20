# Access requests, 2028-04-13

Attendees: Priya, Omar.

- Omar asked for write access to the gold schema. Denied: read-only for analysts.
- Priya asked for read access to samples.tpch. Granted through the analysts group.
- Audit log review done. No unusual access this week.
- Omar will pair with Priya on the SQL style guide.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dq_checks | SKIPPED | 15 | 5,163,546 | 7.9 |
| late_lines_report | RETRY OK | 40 | 4,849,054 | 4.4 |
| returns_check | OK | 30 | 278,809 | 0.8 |
| region_rollup | OK | 12 | 4,514,873 | 4.3 |
| customer_sync | OK | 2 | 8,795,409 | 7.6 |
