# Ad hoc requests, 2026-12-09

Attendees: Ken, Omar.

- Someone used calendar year where fiscal year was meant in a slide. Slide fixed. No rule change.
- Finance asked for a one-time report with 3 decimals for an audit sample. The normal rounding rule does not change.
- Sales asked if SHIP could count as express. No decision. Keep the current rule.
- A partner asked for revenue in euros. We do not convert currency. Answer in dollars.
- Regional team asked whether Egypt belongs to MIDDLE EAST or AFRICA. We follow the nation table as it is.
- The warehouse auto-stopped after 40 minutes idle, as configured.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dq_checks | OK | 12 | 1,308,136 | 7.4 |
| dashboard_refresh | OK | 31 | 7,398,684 | 0.8 |
| revenue_daily | RETRY OK | 15 | 3,237,876 | 8.4 |
| priority_list | RETRY OK | 12 | 1,539,841 | 3.2 |
| region_rollup | RETRY OK | 22 | 8,215,502 | 1.8 |
| returns_check | RETRY OK | 7 | 4,992,923 | 3.1 |
| late_lines_report | SKIPPED | 34 | 4,417,289 | 1.3 |
