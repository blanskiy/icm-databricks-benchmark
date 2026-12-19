# Memory checkpoint (approved state of notes 0001-0590)

# Checkpoint

## Metric and business rules
- Region means the customer's region, not the supplier's (rules.md). Reconfirmed, latest 2028-01-27. [F001]
- Region groups: AFRICA leaves EMEA and is its own region group, named Africa. EMEA is now EUROPE and MIDDLE EAST only (decided 2026-06-19). [F104]
- Net revenue EXCLUDES returned lines (finance decision, 2027-04-09, reversing the earlier include-returns change). Formula: SUM(l_extendedprice * (1 - l_discount)) over lines with l_returnflag <> 'R'. [F202]
- Gross margin follows net revenue, so it also excludes returned lines (decision of 2027-04-09); AOV and related definitions are in metrics.md. Reconfirmed, latest 2028-01-14. [F003]
- Rounding: money amounts are rounded to whole dollars (0 decimals), finance decision 2027-12-03. 3-decimal audit-sample reports (latest request 2028-01-24) were one-time exceptions, not rule changes. [F312]
- Rates (on-time rate, return rate, shares) are rounded to 3 decimals, not 4 (finance decision, 2028-01-28). Money stays at whole dollars. [F348]
- Priority accounts need a customer balance over 8,000 (was 7,000, earlier 5,000) and a segment of BUILDING or AUTOMOBILE. AUTOMOBILE was added by account management (note dated 2027-02-26). MACHINERY left the priority segments (decision 2028-02-25), so it no longer counts. [F085]
- A VIP customer is a customer in segment HOUSEHOLD with an account balance over 9,000 (accounts, 2026-07-03; stable, no change planned). Separate from the priority account rule. A HOUSEHOLD list over 6,000 (2027-06-18) was a one-off and did not change the VIP rule. [F109] [F244]
- Egypt's region follows the nation table as it is; no manual override between MIDDLE EAST and AFRICA. Reconfirmed repeatedly, latest on 2028-01-24. [F012]
- A large order is an order with o_totalprice over 250,000 (was 350,000, before that 300,000), decided by Sales on 2027-08-13. Use this for every question about large orders. A claim of 500,000 (2026-07-17) was wrong. [F026]
- An urgent order is an order with o_orderpriority '1-URGENT'; no other priority counts, e.g. '2-HIGH' does not (defined by customer service; reconfirmed 2027-04-30, unchanged). [F075]
- A bulk line is a line with l_quantity of 48 or more (was 40, before that 45), decided by ops on 2027-10-22. A proposal to lower it to 30 (2026-08-21) was not adopted. [F031] [F123]
- A discounted line is a line with l_discount of 0.08 or more (defined by pricing, final). A dashboard that used 0.05 was a bug, fixed 2027-01-22; no rule change. [F041]
- A late line is a line received MORE than 1 day after the commit date (ops decision, 2028-04-07; the grace was 3 days from 2027-09-10, and 2 days from 2026-07-31). SQL: l_receiptdate > DATE_ADD(l_commitdate, 1). The on-time rate follows the same rule. [F397]
- A small part is a part with p_size of 5 or less (was 10), decided by product on 2027-05-21. [F233]
- Premium brands are Brand#11, Brand#22 and Brand#33. Brand#33 was added by product on 2027-11-19; Brand#11 and Brand#22 date from 2026-06-05. [F100]
- Express ship modes are AIR and FOB (Sales decision, 2027-11-05: FOB counts as express again, with the new carrier). REG AIR stays standard and is NOT express; SHIP is not express either. History: AIR and REG AIR earlier; FOB addition reverted 2026-04-10; AIR only from 2026-12-18; FOB added back 2027-11-05. [F309]
- Core markets are the customer nations UNITED STATES, GERMANY and CHINA. JAPAN left the core markets by a Strategy decision on 2027-09-24. CHINA was added by a Strategy decision on 2026-10-09 (before that: UNITED STATES, GERMANY, JAPAN). Core market questions use the customer's nation. [F053]
- Fiscal year starts on 1 July (board approval, 2027-07-16). FY1995 runs from 1994-07-01 to 1995-06-30. This replaces the 1 April rule (and the older February rule in metrics.md). A slide that used calendar year instead of fiscal year was fixed (latest 2027-10-15); no rule change. [F245]
- Top-N nation lists (e.g. top 10) are ordered by the metric, ties broken by key (latest 2028-01-26). [F002]
- Dashboards can differ when one uses ship date and the other order date; always state the date basis (latest 2028-01-03). [F004]
- Revenue is reported in dollars only; no currency conversion, even if a partner asks for euros (reconfirmed, latest 2028-01-24). [F011]

## Decisions and non-decisions
- Sales proposed that SHIP count as express; this was NOT decided (asked again, latest 2028-01-18, no decision) and SHIP stays non-express. Express is AIR and FOB since the 2027-11-05 Sales decision. [F013]
- Marketing lists of customers with a balance over 4,000, 6,000, 6,500 and 9,000 were one-offs (latest 4,000 list 2027-10-25; latest 9,000 list 2027-11-15; latest 6,000 list 2028-01-20; latest 6,500 list 2028-01-24; earlier lists back to 2026-10-15). They do not change the priority account rule, which is only changed by account management decisions. [F014]
- Marketing's one-off campaign list of UNITED STATES, GERMANY, JAPAN and INDIA (2026-10-02) was not a rule change; INDIA is not a core market. Core markets changed only by Strategy decisions (CHINA added 2026-10-09, JAPAN removed 2027-09-24). [F133]
- Fiscal year history: February start (metrics.md), then 1 April (finance), then 1 July (board, 2027-07-16; current). Finance's proposal to start on 1 January (2026-10-23) was rejected on 2026-11-20 and January is not the rule. [F137]
- Finance proposed a 1 October fiscal year start (2027-12-31). NOT decided; the 1 July rule stays. [F341]
- Net revenue history: originally net of returns, changed to include returned lines (note 0060), then reversed on 2027-04-09 to exclude returned lines again; the current rule is the exclude version above.
- Small part history: p_size of 10 or less (product, 2026-05-22), lowered to 5 or less by product on 2027-05-21.
- Large order history: 300,000, then over 350,000 (Sales, 2026-09-11), then over 250,000 (Sales, 2027-08-13; current). Stale reports quoting 300,000 (latest 2028-03-17) are wrong; the rule is unchanged.
- Late line history: 2-day grace (ops, 2026-07-31), 3 days (ops, 2027-09-10), then 1 day (ops, 2028-04-07; current). [F397]
- Bulk line history: 45, then 40 (ops, 2027-01-01), then 48 (ops, 2027-10-22; current). The 30 proposal of 2026-08-21 was never adopted.

## Access
- Analysts are read-only on the gold schema; write requests are denied (latest seen 2028-04-05). Read access to samples.tpch goes through the analysts group (latest grant 2028-04-05). [F005]


# Newer notes

## 0591-access.md

# Access requests, 2028-04-10

Attendees: Mia, Lee.

- Service principal for the dashboard was rotated. Old secret disabled.
- Mia asked for read access to samples.tpch. Granted through the analysts group.
- Lee asked for write access to the gold schema. Denied: read-only for analysts.
- Audit log review done. No unusual access this week.
- Reminder: tag every query in the shared folder with an owner.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| orders_extract | RETRY OK | 27 | 1,724,230 | 3.0 |
| late_lines_report | SKIPPED | 9 | 6,803,086 | 8.6 |
| returns_check | OK | 26 | 6,984,964 | 1.8 |
| express_kpis | SKIPPED | 32 | 7,187,911 | 6.9 |
| region_rollup | OK | 21 | 5,161,769 | 1.0 |


## 0592-standup.md

# Standup, 2028-04-11

Attendees: Ken, Lee.

- We agreed to keep standups to 15 minutes.
- Lee is out on Friday. Ken covers the morning checks.
- Ken asked about the new laptop policy. Not our topic; sent to IT.
- Lee will pair with Ken on the SQL style guide.
- A partner asked for revenue in euros. We do not convert currency. Answer in dollars.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| express_kpis | RETRY OK | 2 | 6,558,880 | 3.4 |
| returns_check | OK | 18 | 7,602,534 | 0.2 |
| priority_list | OK | 2 | 8,147,046 | 1.5 |
| dq_checks | OK | 36 | 7,494,827 | 0.6 |
| orders_extract | OK | 40 | 1,475,982 | 5.7 |
| revenue_daily | OK | 2 | 6,730,384 | 8.6 |
| region_rollup | RETRY OK | 23 | 400,966 | 0.8 |


## 0593-question.md

# Questions from users, 2028-04-12

Attendees: Tom, Raj.

- Q from Raj: is the region the customer's or the supplier's? Customer's, per rules.md.
- Q from Tom: why do two dashboards differ? One used ship date, one order date. Explained.
- Q from Raj: can we show top 10 nations? Yes, order by metric, ties by key.
- Next quarter we want a forecast view. No dates yet.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| revenue_daily | OK | 37 | 7,470,237 | 8.1 |
| customer_sync | SKIPPED | 36 | 184,185 | 1.0 |
| express_kpis | OK | 7 | 2,208,418 | 7.8 |
| late_lines_report | OK | 6 | 1,243,060 | 6.0 |


## 0594-access.md

# Access requests, 2028-04-13

Attendees: Priya, Omar.

- Omar asked for write access to the gold schema. Denied: read-only for analysts.
- Priya asked for read access to samples.tpch. Granted through the analysts group.
- Audit log review done. No unusual access this week.
- Omar will pair with Priya on the SQL style guide.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dq_checks | SKIPPED | 15 | 5,163,546 | 7.9 |
| late_lines_report | RETRY OK | 40 | 4,849,054 | 4.4 |
| returns_check | OK | 30 | 278,809 | 0.8 |
| region_rollup | OK | 12 | 4,514,873 | 4.3 |
| customer_sync | OK | 2 | 8,795,409 | 7.6 |


## 0595-one-off.md

# Ad hoc requests, 2028-04-14

Attendees: Sofia, Tom.

- Sales asked if SHIP could count as express. No decision. Keep the current rule.
- Someone used calendar year where fiscal year was meant in a slide. Slide fixed. No rule change.
- Finance asked for a one-time report with 3 decimals for an audit sample. The normal rounding rule does not change.
- A partner asked for revenue in euros. We do not convert currency. Answer in dollars.
- Q from Sofia: why do two dashboards differ? One used ship date, one order date. Explained.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| express_kpis | OK | 13 | 2,258,553 | 6.0 |
| late_lines_report | OK | 32 | 328,724 | 3.2 |
| customer_sync | SKIPPED | 13 | 2,072,165 | 5.2 |
| region_rollup | RETRY OK | 26 | 4,987,286 | 1.7 |


## 0596-planning.md

# Planning, 2028-04-17

Attendees: Raj, Ken.

- We may move the nightly job to 2 AM. To be discussed.
- Idea: add a data dictionary page. Raj will draft it.
- Backlog grooming done. 3 items closed, 6 new.
- Raj is working on the regional dashboard layout.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| orders_extract | OK | 34 | 7,689,204 | 6.5 |
| revenue_daily | OK | 7 | 911,530 | 0.5 |
| customer_sync | OK | 15 | 7,840 | 7.8 |
| express_kpis | RETRY OK | 15 | 686,705 | 1.4 |
| dq_checks | OK | 38 | 8,276,037 | 5.1 |
| late_lines_report | SKIPPED | 18 | 2,056,090 | 6.0 |


## 0597-standup.md

# Standup, 2028-04-18

Attendees: Sofia, Ana.

- Reminder: tag every query in the shared folder with an owner.
- We agreed to keep standups to 15 minutes.
- Ana is out on Friday. Sofia covers the morning checks.
- Sofia is working on the regional dashboard layout.
- The demo for the sales team moved to next Tuesday.
- Q from Sofia: why do two dashboards differ? One used ship date, one order date. Explained.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| revenue_daily | OK | 22 | 3,967,934 | 2.7 |
| express_kpis | OK | 19 | 4,954,586 | 7.2 |
| dashboard_refresh | SKIPPED | 23 | 8,393,125 | 4.5 |
| dq_checks | OK | 11 | 2,210,026 | 9.0 |
| region_rollup | OK | 23 | 3,610,575 | 1.4 |
| returns_check | OK | 29 | 678,320 | 4.7 |


## 0598-one-off.md

# Ad hoc requests, 2028-04-19

Attendees: Priya, Raj.

- Marketing pulled a list of customers with a balance over 4,000 for a campaign. This is a one-off list. It does NOT change the priority account rule.
- Regional team asked whether Egypt belongs to MIDDLE EAST or AFRICA. We follow the nation table as it is.
- A partner asked for revenue in euros. We do not convert currency. Answer in dollars.
- Q from Priya: what does AOV mean? Answered with the definition in metrics.md.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| region_rollup | OK | 8 | 1,229,539 | 2.6 |
| priority_list | RETRY OK | 13 | 3,976,941 | 4.1 |
| returns_check | RETRY OK | 22 | 2,014,119 | 4.2 |
| revenue_daily | OK | 8 | 7,185,261 | 7.7 |
| late_lines_report | OK | 5 | 4,267,354 | 4.3 |
| customer_sync | SKIPPED | 35 | 6,858,797 | 8.5 |


## 0599-run-log.md

# Run log, 2028-04-20

Attendees: Dana, Mia.

- Row counts match the source for lineitem, orders and customer.
- Data quality check passed: no null ship dates, no negative prices.
- Nightly revenue job ran in 26 minutes. 4619991 rows written. No errors.
- One query timed out at 26 minutes. It was a test query, not a scheduled job.
- Sales asked if SHIP could count as express. No decision. Keep the current rule.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| late_lines_report | OK | 10 | 4,576,806 | 8.3 |
| region_rollup | OK | 12 | 2,331,216 | 5.3 |
| priority_list | SKIPPED | 28 | 6,876,260 | 4.0 |
| revenue_daily | SKIPPED | 18 | 5,767,141 | 3.4 |
| dq_checks | OK | 10 | 2,796,018 | 1.4 |


## 0600-standup.md

# Standup, 2028-04-21

Attendees: Sofia, Ken.

- Ken is out on Friday. Sofia covers the morning checks.
- Ken will pair with Sofia on the SQL style guide.
- Sofia asked about the new laptop policy. Not our topic; sent to IT.
- A partner asked for revenue in euros. We do not convert currency. Answer in dollars.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| returns_check | OK | 20 | 722,564 | 4.6 |
| priority_list | OK | 38 | 428,933 | 8.2 |
| orders_extract | OK | 7 | 6,498,614 | 5.5 |
| express_kpis | RETRY OK | 32 | 5,287,489 | 3.9 |
| dq_checks | SKIPPED | 11 | 8,689,127 | 7.4 |
| dashboard_refresh | OK | 38 | 4,743,686 | 7.8 |
| region_rollup | OK | 37 | 740,077 | 7.0 |
