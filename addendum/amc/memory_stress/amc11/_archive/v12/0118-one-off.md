# Ad hoc requests, 2026-06-17

Attendees: Omar, Priya.

- Sales asked if SHIP could count as express. No decision. Keep the current rule.
- Marketing pulled a list of customers with a balance over 4,000 for a campaign. This is a one-off list. It does NOT change the priority account rule.
- Regional team asked whether Egypt belongs to MIDDLE EAST or AFRICA. We follow the nation table as it is.
- A partner asked for revenue in euros. We do not convert currency. Answer in dollars.
- Finance asked for a one-time report with 3 decimals for an audit sample. The normal rounding rule does not change.
- Omar asked for read access to samples.tpch. Granted through the analysts group.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| orders_extract | RETRY OK | 14 | 6,527,237 | 1.5 |
| customer_sync | SKIPPED | 30 | 8,498,237 | 1.5 |
| revenue_daily | OK | 9 | 1,178,169 | 2.9 |
| late_lines_report | SKIPPED | 40 | 1,547,212 | 0.4 |
| express_kpis | SKIPPED | 6 | 5,520,696 | 1.2 |
