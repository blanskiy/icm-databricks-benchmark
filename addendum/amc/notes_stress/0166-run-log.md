# Run log, 2026-08-24

Attendees: Omar, Priya.

- Data quality check passed: no null ship dates, no negative prices.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- The warehouse auto-stopped after 15 minutes idle, as configured.
- Nightly revenue job ran in 15 minutes. 2833722 rows written. No errors.
- Q from Omar: what does AOV mean? Answered with the definition in metrics.md.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| region_rollup | RETRY OK | 31 | 4,905,203 | 0.5 |
| dq_checks | OK | 34 | 3,477,196 | 8.6 |
| priority_list | SKIPPED | 6 | 6,043,299 | 8.5 |
| express_kpis | RETRY OK | 28 | 3,540,894 | 2.7 |
| revenue_daily | OK | 14 | 8,365,632 | 5.2 |
| returns_check | RETRY OK | 26 | 4,784,393 | 3.9 |
| late_lines_report | OK | 11 | 7,299,888 | 2.3 |
