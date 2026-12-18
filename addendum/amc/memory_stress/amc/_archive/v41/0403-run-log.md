# Run log, 2027-07-21

Attendees: Mia, Sofia.

- Job cost today: about 12 DBU. Within the daily limit.
- Row counts match the source for lineitem, orders and customer.
- Data quality check passed: no null ship dates, no negative prices.
- One query timed out at 45 minutes. It was a test query, not a scheduled job.
- Nightly revenue job ran in 45 minutes. 552637 rows written. No errors.
- Someone used calendar year where fiscal year was meant in a slide. Slide fixed. No rule change.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| late_lines_report | OK | 39 | 7,727,412 | 0.4 |
| priority_list | RETRY OK | 28 | 957,138 | 2.6 |
| orders_extract | SKIPPED | 32 | 3,385,991 | 0.8 |
| region_rollup | OK | 2 | 8,739,616 | 3.9 |
| express_kpis | RETRY OK | 11 | 3,100,256 | 6.8 |
