# Run log, 2027-11-29

Attendees: Priya, Ken.

- Nightly revenue job ran in 39 minutes. 1181837 rows written. No errors.
- One query timed out at 39 minutes. It was a test query, not a scheduled job.
- Job cost today: about 27 DBU. Within the daily limit.
- Priya asked for read access to samples.tpch. Granted through the analysts group.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| region_rollup | OK | 10 | 7,894,235 | 5.5 |
| returns_check | OK | 27 | 5,493,869 | 7.0 |
| dq_checks | OK | 5 | 1,594,897 | 9.0 |
| revenue_daily | SKIPPED | 22 | 2,023,943 | 6.2 |
| express_kpis | OK | 4 | 1,922,202 | 2.8 |
