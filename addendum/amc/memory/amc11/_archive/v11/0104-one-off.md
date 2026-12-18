# Ad hoc requests, 2026-05-28

Attendees: Tom, Sofia.

- Someone used calendar year where fiscal year was meant in a slide. Slide fixed. No rule change.
- A partner asked for revenue in euros. We do not convert currency. Answer in dollars.
- Regional team asked whether Egypt belongs to MIDDLE EAST or AFRICA. We follow the nation table as it is.
- Data quality check passed: no null ship dates, no negative prices.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| customer_sync | OK | 5 | 1,985,984 | 7.5 |
| priority_list | OK | 32 | 549,295 | 9.0 |
| region_rollup | SKIPPED | 38 | 4,284,684 | 1.9 |
| returns_check | SKIPPED | 36 | 8,523,487 | 7.4 |
| late_lines_report | RETRY OK | 7 | 8,193,993 | 4.6 |
| dq_checks | OK | 18 | 7,763,260 | 7.9 |
