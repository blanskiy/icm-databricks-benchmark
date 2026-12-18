# Ad hoc requests, 2027-06-23

Attendees: Priya, Ana.

- Someone used calendar year where fiscal year was meant in a slide. Slide fixed. No rule change.
- Marketing pulled a list of customers with a balance over 4,000 for a campaign. This is a one-off list. It does NOT change the priority account rule.
- A partner asked for revenue in euros. We do not convert currency. Answer in dollars.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| orders_extract | OK | 33 | 2,058,816 | 1.9 |
| region_rollup | OK | 6 | 8,610,560 | 8.0 |
| returns_check | OK | 27 | 5,628,705 | 3.4 |
| express_kpis | SKIPPED | 10 | 1,369,358 | 7.9 |
| dashboard_refresh | OK | 23 | 6,400,988 | 5.1 |
| dq_checks | OK | 2 | 849,259 | 3.7 |
| revenue_daily | OK | 31 | 2,809,385 | 6.3 |
