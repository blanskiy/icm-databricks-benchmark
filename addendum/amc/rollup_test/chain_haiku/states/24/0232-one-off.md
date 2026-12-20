# Ad hoc requests, 2026-11-24

Attendees: Priya, Omar.

- Finance asked for a one-time report with 3 decimals for an audit sample. The normal rounding rule does not change.
- Someone used calendar year where fiscal year was meant in a slide. Slide fixed. No rule change.
- Sales asked if SHIP could count as express. No decision. Keep the current rule.
- Nightly revenue job ran in 45 minutes. 1467095 rows written. No errors.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| customer_sync | OK | 36 | 4,478,802 | 8.9 |
| revenue_daily | SKIPPED | 7 | 2,842,998 | 9.5 |
| priority_list | SKIPPED | 10 | 6,231,568 | 3.2 |
| late_lines_report | OK | 17 | 7,420,928 | 1.4 |
| dashboard_refresh | SKIPPED | 10 | 2,105,030 | 8.6 |
| returns_check | OK | 8 | 2,740,425 | 5.7 |
| express_kpis | OK | 3 | 6,515,659 | 9.2 |
