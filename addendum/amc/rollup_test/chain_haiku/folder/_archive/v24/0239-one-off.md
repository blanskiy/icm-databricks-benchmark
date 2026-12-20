# Ad hoc requests, 2026-12-03

Attendees: Tom, Sofia.

- A partner asked for revenue in euros. We do not convert currency. Answer in dollars.
- Finance asked for a one-time report with 3 decimals for an audit sample. The normal rounding rule does not change.
- Marketing pulled a list of customers with a balance over 9,000 for a campaign. This is a one-off list. It does NOT change the priority account rule.
- Q from Sofia: can we show top 10 nations? Yes, order by metric, ties by key.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dq_checks | SKIPPED | 2 | 5,850,626 | 9.4 |
| region_rollup | OK | 7 | 2,082,191 | 6.1 |
| revenue_daily | OK | 17 | 6,446,639 | 3.6 |
| express_kpis | OK | 14 | 1,984,435 | 9.5 |
| late_lines_report | OK | 4 | 5,130,469 | 3.1 |
| dashboard_refresh | RETRY OK | 20 | 2,372,071 | 0.4 |
| returns_check | RETRY OK | 36 | 3,059,227 | 4.0 |
