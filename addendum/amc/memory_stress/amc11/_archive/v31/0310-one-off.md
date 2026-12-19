# Ad hoc requests, 2027-03-12

Attendees: Tom, Dana.

- Sales asked if SHIP could count as express. No decision. Keep the current rule.
- Someone used calendar year where fiscal year was meant in a slide. Slide fixed. No rule change.
- Marketing pulled a list of customers with a balance over 6,500 for a campaign. This is a one-off list. It does NOT change the priority account rule.
- A partner asked for revenue in euros. We do not convert currency. Answer in dollars.
- Nightly revenue job ran in 30 minutes. 3750924 rows written. No errors.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dq_checks | OK | 1 | 7,901,192 | 6.9 |
| express_kpis | OK | 28 | 7,398,242 | 7.5 |
| customer_sync | OK | 9 | 4,569,827 | 5.0 |
| priority_list | SKIPPED | 34 | 2,933,404 | 9.2 |
| dashboard_refresh | OK | 31 | 4,300,598 | 0.7 |
