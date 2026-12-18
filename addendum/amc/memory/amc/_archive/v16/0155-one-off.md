# Ad hoc requests, 2026-08-07

Attendees: Sofia, Dana.

- Sales asked if SHIP could count as express. No decision. Keep the current rule.
- Someone used calendar year where fiscal year was meant in a slide. Slide fixed. No rule change.
- Regional team asked whether Egypt belongs to MIDDLE EAST or AFRICA. We follow the nation table as it is.
- Finance asked for a one-time report with 3 decimals for an audit sample. The normal rounding rule does not change.
- Marketing pulled a list of customers with a balance over 6,000 for a campaign. This is a one-off list. It does NOT change the priority account rule.
- Service principal for the dashboard was rotated. Old secret disabled.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dashboard_refresh | OK | 18 | 1,846,970 | 3.8 |
| revenue_daily | OK | 5 | 8,820,450 | 2.2 |
| returns_check | OK | 26 | 2,448,253 | 3.1 |
| customer_sync | OK | 37 | 5,365,414 | 8.2 |
| region_rollup | RETRY OK | 26 | 8,787,224 | 5.0 |
| orders_extract | SKIPPED | 3 | 2,530,893 | 1.0 |
