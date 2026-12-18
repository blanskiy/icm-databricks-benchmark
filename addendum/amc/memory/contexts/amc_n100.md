# Memory checkpoint (approved state of notes 0001-0090)

# Checkpoint

## Business rules in force
- Currency: we do not convert currency. Answer revenue in dollars, even if a partner asks for euros (asked again 2026-03-17, 2026-03-25, 2026-04-24 and 2026-05-01). [F001]
- Net revenue now INCLUDES returned lines (finance decision 2026-02-25). Returns are booked as a separate reserve, so net revenue no longer filters out `l_returnflag = 'R'`. Net revenue is still `SUM(l_extendedprice * (1 - l_discount))`, now over all lines. Gross revenue does not change. [F031]
- Gross margin follows net revenue (metrics.md). Because net revenue now includes returned lines (since 2026-02-25), gross margin is no longer net of returns; before that date it was. Asked again through 2026-04-29, same answer. [F005]
- Fiscal year starts on 1 April, not 1 February (decided 2026-01-20, finance sync). FY1995 runs from 1994-04-01 to 1995-03-31. This replaces the February rule in metrics.md and applies to every fiscal-year question from 2026-01-20. Calendar-year questions do not change (slides that mixed up calendar and fiscal year were fixed 2026-03-25, 2026-04-09, 2026-04-10, 2026-04-16, 2026-04-24 and 2026-04-27, no rule change). [F016]
- Region means the customer's region, not the supplier's (rules.md). Reconfirmed through 2026-05-07. [F002]
- Region groups (decision 2026-04-22, regional review): AFRICA leaves EMEA and is its own region group, named Africa. EMEA is now EUROPE and MIDDLE EAST only. Americas and APAC do not change. Reports that list region groups now show four groups. [F051]
- Express shipping: only ship modes AIR and REG AIR count as express. FOB was added on 2026-02-03 but that change was reverted on 2026-03-10 (sales ops) because the carrier contract fell through. Standard shipping is everything else. [F037]
- SHIP does not count as express. Sales asked (latest 2026-05-08), but there is no decision, so the current rule stays. [F010]
- Priority accounts: account balance over 7,000 (account management decision 2026-04-01; it was 5,000 before). Segments stay BUILDING and MACHINERY. One-off marketing lists by balance (over 9,000, over 6,500, over 6,000, over 4,000, repeated through 2026-05-01) do not change the rule. [F003]
- Rounding: the normal rounding rule is unchanged. One-time 3-decimal audit reports for finance are exceptions only (latest 2026-05-04). [F004]
- Egypt's nation (MIDDLE EAST or AFRICA) follows the nation table as it is; no change (latest asked 2026-05-01). [F011]

## Metric notes
- Dashboards can differ because one uses ship date and the other uses order date. This is expected (explained again through 2026-04-28). [F006]

## Access and team conventions
- Analysts are read-only on the gold schema. Write access requests were denied (2026-01-14, 2026-01-23, 2026-02-12, 2026-02-13, 2026-02-19, 2026-02-20, 2026-02-23, 2026-03-09, 2026-03-12, 2026-03-17, 2026-04-03, 2026-04-07, 2026-04-08, 2026-04-29, 2026-04-30, 2026-05-04). [F012]
- Every query in the shared folder is tagged with an owner. Standups are kept to 15 minutes (reaffirmed 2026-05-05). [F009]

## Open items
- Proposal, not decided: move the fiscal year start to 1 January (Omar, 2026-05-06). Dana is checking audit impact first. The 1 April rule stays for now. [F052]
- No other pending decisions. The SHIP-as-express request is a proposal only. Ideas such as moving the nightly job to 2 AM, adding a data dictionary page, or a forecast view next quarter are not decided.


# Newer notes

## 0091-standup.md

# Standup, 2026-05-11

Attendees: Lee, Raj.

- We agreed to keep standups to 15 minutes.
- Raj is out on Friday. Lee covers the morning checks.
- The demo for the sales team moved to next Tuesday.
- Reminder: tag every query in the shared folder with an owner.
- Raj will pair with Lee on the SQL style guide.
- A partner asked for revenue in euros. We do not convert currency. Answer in dollars.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| orders_extract | RETRY OK | 8 | 4,431,398 | 7.3 |
| dashboard_refresh | OK | 7 | 2,877,308 | 6.8 |
| returns_check | OK | 37 | 2,670,788 | 8.5 |
| priority_list | OK | 6 | 7,187,135 | 6.2 |
| region_rollup | OK | 29 | 8,495,055 | 2.2 |
| express_kpis | OK | 30 | 5,451,085 | 3.7 |
| dq_checks | RETRY OK | 9 | 5,471,020 | 0.9 |


## 0092-access.md

# Access requests, 2026-05-12

Attendees: Tom, Raj.

- Audit log review done. No unusual access this week.
- Service principal for the dashboard was rotated. Old secret disabled.
- Raj asked for write access to the gold schema. Denied: read-only for analysts.
- Tom asked for read access to samples.tpch. Granted through the analysts group.
- Q from Raj: is the region the customer's or the supplier's? Customer's, per rules.md.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| revenue_daily | OK | 15 | 7,814,005 | 8.7 |
| customer_sync | OK | 15 | 1,905,133 | 3.1 |
| orders_extract | SKIPPED | 33 | 4,287,560 | 6.0 |
| express_kpis | OK | 35 | 2,421,220 | 5.3 |


## 0093-one-off.md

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


## 0094-access.md

# Access requests, 2026-05-14

Attendees: Tom, Dana.

- Service principal for the dashboard was rotated. Old secret disabled.
- Tom asked for read access to samples.tpch. Granted through the analysts group.
- Audit log review done. No unusual access this week.
- Dana asked for write access to the gold schema. Denied: read-only for analysts.
- We agreed to keep standups to 15 minutes.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| revenue_daily | SKIPPED | 37 | 6,284,370 | 3.3 |
| late_lines_report | OK | 31 | 2,088,954 | 4.0 |
| customer_sync | OK | 3 | 3,897,146 | 4.9 |
| returns_check | OK | 38 | 3,464,819 | 6.8 |
| dq_checks | RETRY OK | 39 | 3,096,858 | 0.4 |
| orders_extract | OK | 34 | 3,779,570 | 3.3 |


## 0095-planning.md

# Planning, 2026-05-15

Attendees: Ken, Dana.

- Backlog grooming done. 5 items closed, 3 new.
- Next quarter we want a forecast view. No dates yet.
- Idea: add a data dictionary page. Ken will draft it.
- We will review the alerting thresholds next month.
- We may move the nightly job to 2 AM. To be discussed.
- A partner asked for revenue in euros. We do not convert currency. Answer in dollars.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| express_kpis | OK | 3 | 6,188,207 | 4.6 |
| dq_checks | OK | 11 | 4,709,885 | 6.3 |
| region_rollup | SKIPPED | 4 | 7,868,199 | 5.0 |
| orders_extract | OK | 2 | 5,787,938 | 0.5 |
| returns_check | OK | 36 | 7,439,963 | 1.5 |
| revenue_daily | SKIPPED | 17 | 3,973,098 | 9.2 |


## 0096-run-log.md

# Run log, 2026-05-18

Attendees: Omar, Dana.

- Job cost today: about 24 DBU. Within the daily limit.
- Data quality check passed: no null ship dates, no negative prices.
- Row counts match the source for lineitem, orders and customer.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- One query timed out at 42 minutes. It was a test query, not a scheduled job.
- Dana will pair with Omar on the SQL style guide.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| priority_list | OK | 39 | 3,921,460 | 2.7 |
| dq_checks | OK | 14 | 1,881,526 | 5.7 |
| customer_sync | OK | 39 | 3,324,265 | 6.8 |
| dashboard_refresh | OK | 39 | 4,427,186 | 8.4 |
| revenue_daily | OK | 4 | 6,299,330 | 0.5 |
| returns_check | SKIPPED | 1 | 3,120,299 | 7.1 |


## 0097-finance-proposal-january-rejected.md

# Finance proposal january rejected, 2026-05-19

Attendees: Dana, Omar, Raj.

- The 1 January fiscal-year proposal from note 0088 is rejected. The audit cost is too high.
- No change: the fiscal year still starts on 1 April.


## 0098-question.md

# Questions from users, 2026-05-20

Attendees: Ana, Tom.

- Q from Tom: is the region the customer's or the supplier's? Customer's, per rules.md.
- Q from Ana: what does AOV mean? Answered with the definition in metrics.md.
- Q from Ana: why do two dashboards differ? One used ship date, one order date. Explained.
- Q from Ana: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Q from Tom: can we show top 10 nations? Yes, order by metric, ties by key.
- Ana asked for read access to samples.tpch. Granted through the analysts group.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| customer_sync | OK | 39 | 1,689,809 | 8.1 |
| priority_list | OK | 9 | 3,076,654 | 0.7 |
| revenue_daily | OK | 4 | 3,099,813 | 6.6 |
| express_kpis | SKIPPED | 19 | 8,964,498 | 8.9 |
| late_lines_report | SKIPPED | 38 | 8,624,044 | 5.4 |
| orders_extract | OK | 33 | 3,854,069 | 5.5 |


## 0099-planning.md

# Planning, 2026-05-21

Attendees: Omar, Priya.

- Idea: add a data dictionary page. Omar will draft it.
- Next quarter we want a forecast view. No dates yet.
- Backlog grooming done. 4 items closed, 6 new.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| express_kpis | SKIPPED | 31 | 3,912,350 | 4.3 |
| dq_checks | OK | 40 | 6,347,478 | 7.7 |
| dashboard_refresh | SKIPPED | 3 | 4,340,900 | 6.1 |
| returns_check | OK | 14 | 3,348,273 | 1.8 |


## 0100-run-log.md

# Run log, 2026-05-22

Attendees: Ana, Ken.

- The warehouse auto-stopped after 18 minutes idle, as configured.
- Data quality check passed: no null ship dates, no negative prices.
- Nightly revenue job ran in 18 minutes. 5802891 rows written. No errors.
- Row counts match the source for lineitem, orders and customer.
- Q from Ana: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| customer_sync | SKIPPED | 40 | 7,678,716 | 6.4 |
| priority_list | OK | 30 | 1,765,391 | 2.5 |
| returns_check | OK | 8 | 7,279,187 | 4.3 |
| dq_checks | OK | 27 | 4,452,959 | 2.9 |
| late_lines_report | RETRY OK | 23 | 8,318,081 | 6.3 |
| dashboard_refresh | OK | 35 | 2,340,492 | 7.7 |
| revenue_daily | OK | 4 | 4,966,762 | 5.3 |
