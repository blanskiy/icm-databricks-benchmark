# Run log, 2027-06-01

Attendees: Mia, Dana.

- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- Nightly revenue job ran in 37 minutes. 4959972 rows written. No errors.
- Job cost today: about 10 DBU. Within the daily limit.
- Q from Dana: can we show top 10 nations? Yes, order by metric, ties by key.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| express_kpis | OK | 27 | 8,191,411 | 8.1 |
| late_lines_report | OK | 16 | 6,850,419 | 1.5 |
| returns_check | OK | 12 | 8,304,123 | 5.6 |
| dq_checks | RETRY OK | 6 | 3,042,039 | 1.9 |
| region_rollup | RETRY OK | 10 | 5,765,464 | 8.1 |
| revenue_daily | SKIPPED | 27 | 4,628,362 | 4.8 |
