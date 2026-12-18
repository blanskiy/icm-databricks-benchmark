# Access requests, 2027-05-31

Attendees: Priya, Omar.

- Audit log review done. No unusual access this week.
- Service principal for the dashboard was rotated. Old secret disabled.
- Priya asked for read access to samples.tpch. Granted through the analysts group.
- Q from Priya: why do two dashboards differ? One used ship date, one order date. Explained.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| region_rollup | OK | 32 | 6,092,456 | 0.3 |
| dq_checks | OK | 4 | 8,985,073 | 9.3 |
| express_kpis | OK | 19 | 985,670 | 4.4 |
| late_lines_report | OK | 17 | 4,205,682 | 7.9 |
| returns_check | OK | 15 | 4,439,828 | 6.4 |
| priority_list | OK | 9 | 8,310,984 | 8.3 |
| customer_sync | OK | 34 | 4,654,075 | 2.6 |
