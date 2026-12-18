# Ad hoc requests, 2026-05-13

Attendees: Omar, Lee.

- Regional team asked whether Egypt belongs to MIDDLE EAST or AFRICA. We follow the nation table as it is.
- Sales asked if SHIP could count as express. No decision. Keep the current rule.
- Finance asked for a one-time report with 3 decimals for an audit sample. The normal rounding rule does not change.
- Q from Lee: can we show top 10 nations? Yes, order by metric, ties by key.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| returns_check | SKIPPED | 23 | 7,594,500 | 2.9 |
| revenue_daily | OK | 36 | 6,404,703 | 8.3 |
| dq_checks | OK | 40 | 7,981,175 | 4.1 |
| express_kpis | SKIPPED | 10 | 2,763,267 | 2.9 |
| late_lines_report | OK | 24 | 7,489,580 | 4.2 |
| region_rollup | RETRY OK | 31 | 1,173,282 | 7.1 |
| dashboard_refresh | OK | 40 | 2,898,377 | 7.9 |
