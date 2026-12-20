# Ad hoc requests, 2027-09-08

Attendees: Tom, Priya.

- Someone used calendar year where fiscal year was meant in a slide. Slide fixed. No rule change.
- Marketing pulled a list of customers with a balance over 9,000 for a campaign. This is a one-off list. It does NOT change the priority account rule.
- Regional team asked whether Egypt belongs to MIDDLE EAST or AFRICA. We follow the nation table as it is.
- Sales asked if SHIP could count as express. No decision. Keep the current rule.
- Finance asked for a one-time report with 3 decimals for an audit sample. The normal rounding rule does not change.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| late_lines_report | RETRY OK | 8 | 4,538,690 | 1.3 |
| orders_extract | OK | 15 | 8,911,246 | 1.5 |
| revenue_daily | SKIPPED | 31 | 6,594,999 | 8.7 |
| dashboard_refresh | OK | 5 | 479,636 | 1.5 |
