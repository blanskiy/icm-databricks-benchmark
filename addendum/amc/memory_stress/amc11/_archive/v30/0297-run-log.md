# Run log, 2027-02-23

Attendees: Ken, Raj.

- Nightly revenue job ran in 5 minutes. 159285 rows written. No errors.
- The warehouse auto-stopped after 5 minutes idle, as configured.
- Job cost today: about 15 DBU. Within the daily limit.
- Data quality check passed: no null ship dates, no negative prices.
- A partner asked for revenue in euros. We do not convert currency. Answer in dollars.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| late_lines_report | OK | 35 | 2,314,388 | 4.0 |
| customer_sync | SKIPPED | 25 | 2,584,373 | 4.8 |
| revenue_daily | OK | 19 | 6,351,651 | 5.7 |
| express_kpis | RETRY OK | 35 | 5,036,239 | 4.9 |
| dq_checks | OK | 6 | 6,776,797 | 6.2 |
| priority_list | OK | 13 | 5,158,125 | 8.0 |
| region_rollup | SKIPPED | 19 | 452,533 | 0.4 |
