# Access requests, 2027-08-18

Attendees: Ana, Raj.

- Audit log review done. No unusual access this week.
- Ana asked for read access to samples.tpch. Granted through the analysts group.
- Raj asked for write access to the gold schema. Denied: read-only for analysts.
- Someone used calendar year where fiscal year was meant in a slide. Slide fixed. No rule change.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| express_kpis | SKIPPED | 33 | 1,080,795 | 2.0 |
| orders_extract | OK | 39 | 5,310,098 | 4.9 |
| dq_checks | RETRY OK | 24 | 2,515,809 | 5.3 |
| revenue_daily | SKIPPED | 17 | 8,340,192 | 1.1 |
| customer_sync | OK | 28 | 2,880,770 | 0.3 |
| returns_check | OK | 36 | 2,891,722 | 0.9 |
| region_rollup | RETRY OK | 26 | 3,906,643 | 6.5 |
