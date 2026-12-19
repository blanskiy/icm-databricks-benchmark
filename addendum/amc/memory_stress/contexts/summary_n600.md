# Memory summary (notes 0001-0590)

# summary.md

## Business rules and answers
Full rule texts are in `rules.md` and `metrics.md`. The decisions below win where they conflict. Check those files for exact definitions.

- **Net revenue (decision 2027-04-09, Dana, finance, with Omar and Raj):** excludes returned lines: `SUM(l_extendedprice * (1 - l_discount))` over lines with `l_returnflag <> 'R'`. This reverses the 2026-03-27 decision (Dana, Omar), which included returned lines from 2026-03-27 to 2027-04-09. For periods in between, state which rule was used if the difference matters.
- **Gross margin:** follows net revenue (re-asked through 2028-04-06). Since 2027-04-09 it is net of returns. From 2026-03-27 to 2027-04-09 it was not. See metrics.md for the rest of the definition.
- **Rounding of money (decision 2027-12-03, Dana, with Raj):** money is rounded to **whole dollars (0 decimals)**. This replaced the earlier normal money rounding in rules.md. For earlier reports, state which rounding was used if it matters. Finance's 3-decimal audit reports (latest 2028-03-31) were one-time exceptions and did not change the rule.
- **Rounding of rates (decision 2028-01-28, Dana, with Ken):** rates (on-time rate, return rate, shares) are rounded to **3 decimals**, no longer 4. For reports before 2028-01-28, state that 4 decimals were used if it matters.
- **Fiscal year (decision 2027-07-16, board; Dana and Raj):** starts on **1 July**. FY1995 runs 1994-07-01 to 1995-06-30. This replaces the 1 April rule (2026-02-13, Dana), which had replaced the February rule in metrics.md. For earlier reporting, state which start month was used. Keep fiscal and calendar year distinct. Slides that wrongly used calendar year were fixed with no rule change (latest 2028-04-03). Finance's 1 January proposal was rejected on 2026-11-20. A proposal to move the start to 1 October (Dana, Omar, 2027-12-31) is not decided. The 1 July rule stays.
- **Late line / on-time rate (decision 2028-04-07, Ken, operations, with Raj):** grace period is **1 day**. A line is late only if `l_receiptdate > DATE_ADD(l_commitdate, 1)`. Up to 1 day after commit is not late. The on-time rate follows the same rule. This replaces the 3-day rule (2027-09-10, Ken, with Raj), which had replaced the 2-day rule (2026-07-31, Ken, with Raj). For earlier periods, state which grace period was used.
- **Priority accounts (decision 2028-02-25, Lee, account management, with Raj):** a customer needs `c_acctbal > 8000` and a segment of **BUILDING or AUTOMOBILE**. **MACHINERY has left.** This replaces the 2027-02-26 rule (over 8,000; BUILDING, MACHINERY or AUTOMOBILE). Before that the rule was over 7,000 with BUILDING and MACHINERY (2026-05-08), and before that 5,000. For periods before 2028-02-25, state which segment list was used if the difference matters. Marketing's one-off high-balance lists (over 4,000, 6,000, 6,500, 9,000; latest 4,000 on 2028-03-31) never changed the rule.
- **VIP customer (2026-07-03, Lee, with Raj):** `c_mktsegment = 'HOUSEHOLD' AND c_acctbal > 9000`. Stable. A one-off HOUSEHOLD list over 6,000 (2027-06-18) did not change it. Separate from priority accounts.
- **Premium brands (decision 2027-11-19, Ana, product, with Raj):** `p_brand IN ('Brand#11', 'Brand#22', 'Brand#33')`. This adds Brand#33 to the 2026-06-05 rule (Brand#11 and Brand#22). For earlier periods, state which list was used.
- **Large order (decision 2027-08-13, Mia, sales ops, with Raj):** `o_totalprice > 250000`. This replaces 350,000 (2026-09-11), which had replaced 300,000 (2026-01-30). For earlier periods, state which threshold was used. Tom's 2026-07-17 claim of 500,000 was wrong. A report citing 300,000 (2028-03-17) was using the old number; the rule is unchanged at 250,000.
- **Urgent order (2026-04-24, Tom, customer service, with Raj):** `o_orderpriority = '1-URGENT'` only. '2-HIGH' does not count (re-confirmed 2027-04-30).
- **Bulk line (decision 2027-10-22, Ken, with Raj):** `l_quantity >= 48`. This replaces 40 (2027-01-01), which had replaced 45 (2026-02-06). State which threshold was used for earlier periods. Ken's 2026-08-21 proposal of 30 was not adopted.
- **Discounted line (2026-02-20, Priya, pricing):** `l_discount >= 0.08`, final. A dashboard that used 0.05 was a bug, fixed 2027-01-22. No rule change.
- **Small part (decision 2027-05-21, Ana, with Raj):** `p_size <= 5`. This replaces 10 (2026-05-22).
- **Express (decision 2027-11-05, Mia, sales, with Raj):** `l_shipmode IN ('AIR', 'FOB')`. **REG AIR stays standard.** This replaces the 2026-12-18 rule (AIR only). Before that it was AIR and REG AIR. State which rule was used for earlier periods. Sales keeps asking whether SHIP could count as express (latest 2028-02-28). There is no decision, so SHIP stays excluded.
- **Core markets (decision 2027-09-24, Sofia, strategy, with Raj):** customer nations **UNITED STATES, GERMANY and CHINA**. **JAPAN has left.** This replaces the 2026-10-09 list (UNITED STATES, GERMANY, JAPAN, CHINA), which replaced an earlier three-nation list (2026-03-13). State which list was used for earlier periods. Use the **customer's** nation. Marketing's one-off list adding INDIA (2026-10-02) did not change the rule.
- **Region:** always the **customer's** region, not the supplier's (rules.md; re-confirmed 2028-03-30).
- **EMEA grouping (decision 2026-06-19, Sofia, with Dana):** AFRICA is its own region group, **Africa**. EMEA is **EUROPE and MIDDLE EAST only**.
- **AOV:** use the definition in metrics.md (re-asked through 2028-04-06).
- **Top N nations:** order by the metric, break ties by key (re-confirmed 2028-04-06; top 10 is fine).
- **Ship date vs order date:** dashboards that differ often differ only because of this (explained again 2028-03-27). State which date basis is used.
- **Nation and region mapping:** follow the nation table as it is. Egypt stays wherever the table puts it (asked again 2028-03-31). Do not reassign ad hoc.
- **Currency:** no conversion. Report revenue in dollars only, even if a partner asks for euros (latest 2028-04-06).

## Access and security
- Analysts have read-only access to the gold schema. Write requests are denied. Requesters so far: Raj, Omar, Lee, Ken, Dana, Sofia, Tom, Ana, Priya, Mia. Latest denials: Priya (2028-04-05), Raj (2028-03-22), Sofia (2028-03-13).
- Read access to `samples.tpch` is granted through the analysts group (latest: Ana 2028-04-05, Lee 2028-03-13, Tom 2028-03-10; everyone who asked was granted).
- The dashboard service principal was rotated and the old secret disabled (latest 2028-03-22).
- The weekly audit log review found no unusual access (latest 2028-04-05).

## Operations
- The warehouse auto-stops when idle (about 20 minutes, as configured; auto-stops after 27 minutes idle on 2028-03-23 and 33 minutes idle on 2028-04-05 were seen, noted as configured).
- There is a daily DBU limit. Observed days were within it.
- Timed-out queries seen so far were test queries, not scheduled jobs (latest 2028-03-23).
- Jobs: revenue_daily, priority_list, region_rollup, late_lines_report, dq_checks, returns_check, express_kpis, orders_extract, customer_sync, dashboard_refresh.
- Status is mostly OK. Occasional SKIPPED or RETRY OK runs occur on many jobs, with no cause noted (latest through 2028-04-06). orders_extract retries were caused by a network blip (latest 2028-04-04). Per-run numbers are routine and not kept.
- Nightly revenue job runs without errors.
- Row counts match the source for lineitem, orders and customer (latest 2028-03-23).
- The data quality check passes (no null ship dates, no negative prices; latest 2028-03-14).
- Housekeeping: tag every query in the shared folder with an owner. Standups are kept to 15 minutes. The sales team demo moved to next Tuesday (latest 2028-04-03). Laptop policy questions go to IT (latest 2028-03-30). Backlog grooming is routine (latest 2028-04-04: 8 closed, 3 new).

## Open ideas (no dates)
- A forecast view is wanted next quarter (restated 2028-04-04).
- A data dictionary page is proposed. The drafter is not settled. Omar was named on 2028-04-04, Priya on 2028-03-16, Mia on 2028-03-01, Raj on 2028-02-18, Tom on 2028-02-11, and others earlier.
- A SQL style guide is in progress, with no fixed owner (pairings vary by note, e.g. Raj with Ken 2028-04-03, Raj with Tom 2028-03-10, Priya with Tom 2028-03-07).
- Moving the nightly job to 2 AM is under discussion, with no decision (latest 2028-04-04).
- Alerting thresholds will be reviewed next month (restated 2028-04-04).
- The regional dashboard layout is in progress (latest: Ken 2028-04-03, Priya 2028-03-30, Sofia 2028-03-21; many others named earlier).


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
