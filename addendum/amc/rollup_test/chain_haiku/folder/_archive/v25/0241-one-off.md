# Ad hoc requests, 2026-12-07

Attendees: Sofia, Ken.

- A partner asked for revenue in euros. We do not convert currency. Answer in dollars.
- Sales asked if SHIP could count as express. No decision. Keep the current rule.
- Regional team asked whether Egypt belongs to MIDDLE EAST or AFRICA. We follow the nation table as it is.
- Finance asked for a one-time report with 3 decimals for an audit sample. The normal rounding rule does not change.
- Marketing pulled a list of customers with a balance over 9,000 for a campaign. This is a one-off list. It does NOT change the priority account rule.
- Nightly revenue job ran in 10 minutes. 1286979 rows written. No errors.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dq_checks | OK | 35 | 2,465,713 | 3.2 |
| dashboard_refresh | SKIPPED | 25 | 6,180,573 | 8.5 |
| revenue_daily | OK | 32 | 1,589,577 | 5.8 |
| late_lines_report | OK | 31 | 1,861,317 | 9.3 |
| customer_sync | OK | 26 | 3,595,281 | 3.1 |
