# Ad hoc requests, 2026-02-16

Attendees: Ken, Sofia.

- Regional team asked whether Egypt belongs to MIDDLE EAST or AFRICA. We follow the nation table as it is.
- Someone used calendar year where fiscal year was meant in a slide. Slide fixed. No rule change.
- Sales asked if SHIP could count as express. No decision. Keep the current rule.
- Finance asked for a one-time report with 3 decimals for an audit sample. The normal rounding rule does not change.
- A partner asked for revenue in euros. We do not convert currency. Answer in dollars.
- Data quality check passed: no null ship dates, no negative prices.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| orders_extract | OK | 22 | 5,413,197 | 2.4 |
| dashboard_refresh | RETRY OK | 2 | 1,738,339 | 0.8 |
| late_lines_report | SKIPPED | 2 | 5,806,878 | 8.6 |
| priority_list | OK | 39 | 8,148,449 | 1.7 |
