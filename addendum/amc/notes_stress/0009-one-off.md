# Ad hoc requests, 2026-01-15

Attendees: Raj, Tom.

- A partner asked for revenue in euros. We do not convert currency. Answer in dollars.
- Finance asked for a one-time report with 3 decimals for an audit sample. The normal rounding rule does not change.
- Regional team asked whether Egypt belongs to MIDDLE EAST or AFRICA. We follow the nation table as it is.
- One query timed out at 25 minutes. It was a test query, not a scheduled job.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dq_checks | OK | 14 | 2,484,334 | 6.8 |
| priority_list | RETRY OK | 38 | 831,455 | 5.3 |
| express_kpis | RETRY OK | 35 | 181,470 | 1.1 |
| region_rollup | SKIPPED | 13 | 2,044,528 | 2.0 |
