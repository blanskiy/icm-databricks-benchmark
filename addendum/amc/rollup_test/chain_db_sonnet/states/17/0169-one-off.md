# Ad hoc requests, 2026-08-27

Attendees: Dana, Sofia.

- A partner asked for revenue in euros. We do not convert currency. Answer in dollars.
- Someone used calendar year where fiscal year was meant in a slide. Slide fixed. No rule change.
- Regional team asked whether Egypt belongs to MIDDLE EAST or AFRICA. We follow the nation table as it is.
- Sales asked if SHIP could count as express. No decision. Keep the current rule.
- Sofia asked for write access to the gold schema. Denied: read-only for analysts.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| region_rollup | SKIPPED | 1 | 6,325,075 | 1.1 |
| revenue_daily | OK | 34 | 4,882,298 | 4.5 |
| dq_checks | OK | 28 | 3,937,410 | 2.0 |
| returns_check | OK | 14 | 5,652,560 | 6.6 |
| express_kpis | OK | 26 | 8,625,248 | 5.8 |
| orders_extract | OK | 24 | 5,531,670 | 7.3 |
| customer_sync | RETRY OK | 34 | 7,164,333 | 2.7 |
