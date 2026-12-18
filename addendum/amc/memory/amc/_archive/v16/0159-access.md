# Access requests, 2026-08-13

Attendees: Mia, Omar.

- Audit log review done. No unusual access this week.
- Mia asked for read access to samples.tpch. Granted through the analysts group.
- Omar asked for write access to the gold schema. Denied: read-only for analysts.
- We may move the nightly job to 2 AM. To be discussed.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| region_rollup | OK | 8 | 8,891,042 | 9.2 |
| returns_check | SKIPPED | 26 | 7,777,210 | 2.7 |
| revenue_daily | OK | 40 | 2,850,579 | 1.3 |
| orders_extract | OK | 9 | 8,133,563 | 8.1 |
| customer_sync | OK | 12 | 7,313,484 | 5.7 |
