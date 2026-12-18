# Access requests, 2026-05-12

Attendees: Tom, Raj.

- Audit log review done. No unusual access this week.
- Service principal for the dashboard was rotated. Old secret disabled.
- Raj asked for write access to the gold schema. Denied: read-only for analysts.
- Tom asked for read access to samples.tpch. Granted through the analysts group.
- Q from Raj: is the region the customer's or the supplier's? Customer's, per rules.md.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| revenue_daily | OK | 15 | 7,814,005 | 8.7 |
| customer_sync | OK | 15 | 1,905,133 | 3.1 |
| orders_extract | SKIPPED | 33 | 4,287,560 | 6.0 |
| express_kpis | OK | 35 | 2,421,220 | 5.3 |
