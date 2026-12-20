# Ad hoc requests, 2027-08-24

Attendees: Sofia, Tom.

- Regional team asked whether Egypt belongs to MIDDLE EAST or AFRICA. We follow the nation table as it is.
- Finance asked for a one-time report with 3 decimals for an audit sample. The normal rounding rule does not change.
- Someone used calendar year where fiscal year was meant in a slide. Slide fixed. No rule change.
- Sales asked if SHIP could count as express. No decision. Keep the current rule.
- Data quality check passed: no null ship dates, no negative prices.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dashboard_refresh | OK | 16 | 4,711,250 | 7.1 |
| express_kpis | OK | 7 | 4,689,818 | 0.6 |
| late_lines_report | SKIPPED | 24 | 5,803,894 | 0.4 |
| revenue_daily | OK | 2 | 5,420,989 | 0.9 |
