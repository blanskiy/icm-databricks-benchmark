# Questions from users, 2026-01-28

Attendees: Tom, Omar.

- Q from Tom: what does AOV mean? Answered with the definition in metrics.md.
- Q from Omar: is the region the customer's or the supplier's? Customer's, per rules.md.
- Q from Omar: can we show top 10 nations? Yes, order by metric, ties by key.
- Q from Tom: why do two dashboards differ? One used ship date, one order date. Explained.
- The warehouse auto-stopped after 16 minutes idle, as configured.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| revenue_daily | RETRY OK | 3 | 8,009,778 | 4.2 |
| region_rollup | RETRY OK | 6 | 2,311,484 | 4.8 |
| returns_check | RETRY OK | 17 | 7,730,612 | 8.2 |
| dashboard_refresh | OK | 12 | 4,787,730 | 0.9 |
| customer_sync | OK | 30 | 5,669,538 | 9.0 |
| priority_list | SKIPPED | 17 | 7,234,194 | 9.1 |
