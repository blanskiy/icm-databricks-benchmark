# Memory checkpoint (approved state of notes 0001-0290)

# Checkpoint

## Metric and business rules
- Region means the customer's region, not the supplier's (rules.md). Reconfirmed, latest 2026-11-25. [F001]
- Region groups: AFRICA leaves EMEA and is its own region group, named Africa. EMEA is now EUROPE and MIDDLE EAST only (decided 2026-06-19). [F104]
- Net revenue INCLUDES returned lines (decided by finance, controller). Formula: SUM(l_extendedprice * (1 - l_discount)) over all lines. This replaces the earlier net-of-returns definition. [F062]
- Gross margin follows net revenue, so it also includes returned lines (reconfirmed, latest 2026-11-25); AOV and related definitions are in metrics.md. [F003]
- Priority accounts need a customer balance over 7,000 (was 5,000), decided by account management on 2026-05-08. Segments stay BUILDING and MACHINERY. [F085]
- A VIP customer is a customer in segment HOUSEHOLD with an account balance over 9,000 (accounts, 2026-07-03; stable, no change planned). Separate from the priority account rule. [F109]
- Egypt's region follows the nation table as it is; no manual override between MIDDLE EAST and AFRICA. Reconfirmed repeatedly, latest on 2026-12-02. [F012]
- A large order is an order with o_totalprice over 350,000 (was 300,000), decided by Sales on 2026-09-11. Use this for every question about large orders. A claim of 500,000 (2026-07-17) was wrong. [F026]
- An urgent order is an order with o_orderpriority '1-URGENT'; no other priority counts (defined by customer service). [F075]
- A bulk line is a line with l_quantity of 40 or more (was 45), decided by ops on 2027-01-01. A proposal to lower it to 30 (2026-08-21) was not adopted; the decision settled at 40. [F031] [F123]
- A discounted line is a line with l_discount of 0.08 or more (defined by pricing, final). A dashboard that used 0.05 was a bug, fixed 2027-01-22; no rule change. [F041]
- A late line is a line received MORE than 2 days after the commit date (ops decision, 2026-07-31). SQL: l_receiptdate > DATE_ADD(l_commitdate, 2). The on-time rate follows the same rule. [F118]
- A small part is a part with p_size of 10 or less (defined by product, 2026-05-22). [F095]
- Premium brands are Brand#11 and Brand#22 (defined by product, 2026-06-05). [F100]
- Express ship modes are AIR only (Sales decision, 2026-12-18). REG AIR moved to standard and is NOT express. Earlier rule was AIR and REG AIR; the FOB addition was reverted on 2026-04-10, so FOB is NOT express; SHIP is not express either. [F146]
- Core markets are the customer nations UNITED STATES, GERMANY, JAPAN and CHINA. CHINA was added by a Strategy decision on 2026-10-09 (previously only the first three). Core market questions use the customer's nation. [F053]
- Fiscal year starts on 1 April (decided by finance), not 1 February. FY1995 runs from 1994-04-01 to 1995-03-31. This replaces the February rule in metrics.md. A proposal to start on 1 January (2026-10-23) was rejected on 2026-11-20; April stays. A slide that used calendar year instead of fiscal year (2027-01-25) was fixed; no rule change. [F036] [F137]
- Top-N nation lists (e.g. top 10) are ordered by the metric, ties broken by key (latest 2026-12-03). [F002]
- Dashboards can differ when one uses ship date and the other order date; always state the date basis (latest 2026-12-02). [F004]
- Revenue is reported in dollars only; no currency conversion (reconfirmed, latest 2026-12-03). [F011]
- The normal rounding rule is unchanged; a 3-decimal audit-sample report was a one-time exception (requested again, latest 2026-12-04, no rule change). [F015]

## Decisions and non-decisions
- Sales proposed that SHIP count as express; this was NOT decided (asked again, latest on 2026-12-17, no decision) and SHIP stays non-express. Express is AIR only since the 2026-12-18 Sales decision. [F013]
- Marketing lists of customers with a balance over 4,000, 6,000, 6,500 and 9,000 were one-offs. They do not change the priority account rule, which is only changed by the account management decision above. Latest one-offs: 2027-02-09 and 2027-02-02 (4,000 lists); earlier 2026-12-03 (9,000 list); 2026-12-02 (9,000 list); 2026-11-11 (4,000 list); 2026-10-15 (6,500 list). [F014]
- Marketing's one-off campaign list of UNITED STATES, GERMANY, JAPAN and INDIA (2026-10-02) was not a rule change; INDIA is not a core market. Core markets changed only by the Strategy decision adding CHINA. [F133]
- Finance's proposal to move the fiscal year start to 1 January (2026-10-23) was rejected on 2026-11-20; the fiscal year stays at 1 April. [F137]

## Access
- Analysts are read-only on the gold schema; write requests are denied (latest seen 2027-02-01). Read access to samples.tpch goes through the analysts group (latest grant 2027-02-01). [F005]


# Newer notes

## 0291-access.md

# Access requests, 2027-02-15

Attendees: Dana, Omar.

- Service principal for the dashboard was rotated. Old secret disabled.
- Omar asked for write access to the gold schema. Denied: read-only for analysts.
- Audit log review done. No unusual access this week.
- Dana asked for read access to samples.tpch. Granted through the analysts group.
- Sales asked if SHIP could count as express. No decision. Keep the current rule.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dashboard_refresh | OK | 6 | 1,708,639 | 2.0 |
| returns_check | OK | 10 | 3,665,966 | 3.2 |
| orders_extract | SKIPPED | 2 | 5,481,589 | 5.7 |
| dq_checks | OK | 10 | 8,707,461 | 1.5 |


## 0292-run-log.md

# Run log, 2027-02-16

Attendees: Ana, Raj.

- Row counts match the source for lineitem, orders and customer.
- Nightly revenue job ran in 10 minutes. 2035374 rows written. No errors.
- The warehouse auto-stopped after 10 minutes idle, as configured.
- Data quality check passed: no null ship dates, no negative prices.
- Job cost today: about 2 DBU. Within the daily limit.
- We may move the nightly job to 2 AM. To be discussed.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| express_kpis | OK | 17 | 6,324,767 | 5.0 |
| revenue_daily | SKIPPED | 39 | 1,202,134 | 0.6 |
| dashboard_refresh | OK | 18 | 932,497 | 2.1 |
| late_lines_report | SKIPPED | 38 | 6,047,533 | 1.0 |
| customer_sync | OK | 15 | 2,568,407 | 9.2 |
| orders_extract | OK | 18 | 3,134,504 | 4.7 |


## 0293-one-off.md

# Ad hoc requests, 2027-02-17

Attendees: Ana, Tom.

- Someone used calendar year where fiscal year was meant in a slide. Slide fixed. No rule change.
- Marketing pulled a list of customers with a balance over 9,000 for a campaign. This is a one-off list. It does NOT change the priority account rule.
- A partner asked for revenue in euros. We do not convert currency. Answer in dollars.
- Service principal for the dashboard was rotated. Old secret disabled.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| returns_check | SKIPPED | 37 | 5,123,863 | 7.7 |
| customer_sync | OK | 16 | 277,250 | 4.0 |
| late_lines_report | OK | 4 | 7,531,823 | 3.6 |
| dq_checks | OK | 1 | 5,293,225 | 2.5 |
| orders_extract | SKIPPED | 5 | 8,693,400 | 5.7 |


## 0294-standup.md

# Standup, 2027-02-18

Attendees: Mia, Lee.

- Lee is out on Friday. Mia covers the morning checks.
- Lee will pair with Mia on the SQL style guide.
- Mia is working on the regional dashboard layout.
- Mia asked about the new laptop policy. Not our topic; sent to IT.
- Next quarter we want a forecast view. No dates yet.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| region_rollup | OK | 22 | 72,738 | 8.2 |
| dashboard_refresh | RETRY OK | 22 | 5,451,170 | 1.3 |
| returns_check | OK | 23 | 4,063,922 | 2.2 |
| express_kpis | OK | 16 | 7,612,124 | 4.8 |


## 0295-question.md

# Questions from users, 2027-02-19

Attendees: Tom, Ken.

- Q from Tom: why do two dashboards differ? One used ship date, one order date. Explained.
- Q from Ken: can we show top 10 nations? Yes, order by metric, ties by key.
- Q from Ken: is the region the customer's or the supplier's? Customer's, per rules.md.
- Reminder: tag every query in the shared folder with an owner.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| returns_check | OK | 13 | 7,575,965 | 3.1 |
| late_lines_report | OK | 1 | 5,248,481 | 9.1 |
| customer_sync | RETRY OK | 20 | 131,588 | 7.8 |
| region_rollup | SKIPPED | 37 | 4,794,925 | 9.4 |


## 0296-standup.md

# Standup, 2027-02-22

Attendees: Priya, Lee.

- Reminder: tag every query in the shared folder with an owner.
- Priya asked about the new laptop policy. Not our topic; sent to IT.
- The demo for the sales team moved to next Tuesday.
- Job cost today: about 7 DBU. Within the daily limit.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| region_rollup | RETRY OK | 20 | 1,446,012 | 7.4 |
| revenue_daily | OK | 37 | 3,448,498 | 3.9 |
| returns_check | OK | 5 | 5,432,179 | 0.4 |
| priority_list | OK | 31 | 8,824,255 | 9.4 |
| orders_extract | OK | 27 | 1,958,029 | 8.6 |
| late_lines_report | OK | 2 | 4,574,699 | 0.8 |


## 0297-run-log.md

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


## 0298-access.md

# Access requests, 2027-02-24

Attendees: Tom, Dana.

- Dana asked for write access to the gold schema. Denied: read-only for analysts.
- Service principal for the dashboard was rotated. Old secret disabled.
- Tom asked for read access to samples.tpch. Granted through the analysts group.
- Next quarter we want a forecast view. No dates yet.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| customer_sync | SKIPPED | 14 | 6,895,244 | 1.5 |
| orders_extract | OK | 7 | 8,084,258 | 1.2 |
| revenue_daily | SKIPPED | 22 | 1,941,230 | 6.2 |
| region_rollup | SKIPPED | 3 | 8,164,025 | 6.7 |
| dashboard_refresh | RETRY OK | 26 | 4,290,423 | 7.7 |
| late_lines_report | SKIPPED | 15 | 1,066,102 | 3.2 |


## 0299-question.md

# Questions from users, 2027-02-25

Attendees: Dana, Raj.

- Q from Dana: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Q from Dana: why do two dashboards differ? One used ship date, one order date. Explained.
- Q from Dana: what does AOV mean? Answered with the definition in metrics.md.
- Q from Raj: is the region the customer's or the supplier's? Customer's, per rules.md.
- The demo for the sales team moved to next Tuesday.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| priority_list | RETRY OK | 5 | 4,243,220 | 5.0 |
| express_kpis | SKIPPED | 4 | 1,162,202 | 6.0 |
| returns_check | OK | 24 | 7,764,383 | 3.7 |
| late_lines_report | OK | 10 | 3,254,809 | 3.6 |
| customer_sync | SKIPPED | 21 | 1,619,584 | 6.9 |
| dashboard_refresh | OK | 37 | 3,475,028 | 7.3 |


## 0300-accounts-priority-8000.md

# Accounts priority 8000, 2027-02-26

Attendees: Lee, Raj.

- Decision: priority accounts are customers with a balance over 8,000 in segment BUILDING, MACHINERY or AUTOMOBILE.
