# Access requests, 2026-06-09

Attendees: Ken, Dana.

- Audit log review done. No unusual access this week.
- Service principal for the dashboard was rotated. Old secret disabled.
- Ken asked for read access to samples.tpch. Granted through the analysts group.
- Dana asked for write access to the gold schema. Denied: read-only for analysts.
- Q from Dana: is the region the customer's or the supplier's? Customer's, per rules.md.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| region_rollup | OK | 18 | 4,944,042 | 6.7 |
| priority_list | RETRY OK | 29 | 3,120,140 | 1.5 |
| late_lines_report | OK | 8 | 688,654 | 4.5 |
| express_kpis | OK | 22 | 7,163,427 | 4.7 |
