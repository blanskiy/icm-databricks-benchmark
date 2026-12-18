# Access requests, 2028-01-17

Attendees: Mia, Raj.

- Mia asked for read access to samples.tpch. Granted through the analysts group.
- Audit log review done. No unusual access this week.
- Raj asked for write access to the gold schema. Denied: read-only for analysts.
- Service principal for the dashboard was rotated. Old secret disabled.
- Q from Raj: is the region the customer's or the supplier's? Customer's, per rules.md.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| returns_check | OK | 29 | 1,341,150 | 1.3 |
| region_rollup | SKIPPED | 25 | 6,517,161 | 2.2 |
| priority_list | SKIPPED | 26 | 2,353,201 | 6.6 |
| orders_extract | OK | 32 | 8,789,728 | 7.2 |
