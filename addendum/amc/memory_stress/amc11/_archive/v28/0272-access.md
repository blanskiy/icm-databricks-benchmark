# Access requests, 2027-01-19

Attendees: Lee, Omar.

- Lee asked for read access to samples.tpch. Granted through the analysts group.
- Audit log review done. No unusual access this week.
- Service principal for the dashboard was rotated. Old secret disabled.
- A partner asked for revenue in euros. We do not convert currency. Answer in dollars.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| late_lines_report | OK | 21 | 441,161 | 9.3 |
| revenue_daily | RETRY OK | 38 | 5,384,673 | 6.9 |
| orders_extract | RETRY OK | 31 | 4,557,152 | 2.0 |
| returns_check | OK | 4 | 4,924,653 | 8.8 |
| customer_sync | SKIPPED | 26 | 6,552,909 | 5.8 |
| express_kpis | OK | 18 | 7,774,925 | 2.8 |
