# Access requests, 2026-06-12

Attendees: Ken, Raj.

- Service principal for the dashboard was rotated. Old secret disabled.
- Audit log review done. No unusual access this week.
- Ken asked for read access to samples.tpch. Granted through the analysts group.
- Q from Raj: can we show top 10 nations? Yes, order by metric, ties by key.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| returns_check | OK | 17 | 8,700,133 | 5.6 |
| late_lines_report | RETRY OK | 10 | 8,924,290 | 3.7 |
| customer_sync | RETRY OK | 23 | 7,743,962 | 7.5 |
| dq_checks | RETRY OK | 39 | 2,680,411 | 9.3 |
| orders_extract | OK | 2 | 2,191,877 | 7.9 |
