# Memory checkpoint (approved state of notes 0001-0190)

# Checkpoint

## Business rules in force
- Currency: we do not convert currency. Answer revenue in dollars, even if a partner asks for euros (asked again 2026-03-17, 2026-03-25, 2026-04-24, 2026-05-01, 2026-05-11, 2026-05-15, 2026-05-25, 2026-05-28, 2026-06-08, 2026-06-29 and 2026-06-30; also 2026-07-22, 2026-08-06, 2026-08-17 and 2026-08-20). [F001]
- Rounding (finance decision 2026-09-18, Dana/Raj): money amounts are rounded to whole dollars (0 decimals) in every answer. Rates keep 4 decimals. This replaces the earlier normal rounding rule. One-time 3-decimal audit reports for finance had been exceptions to the old rule (latest 2026-09-09); the new decision says every answer and records no exception. [F004]
- Net revenue EXCLUDES returned lines (finance decision 2026-08-19, Dana/Omar/Raj; the auditors rejected the returns reserve). Net revenue is `SUM(l_extendedprice * (1 - l_discount))` over lines with `l_returnflag <> 'R'`, as in the original metrics.md. This reverses the 2026-02-25 change, under which net revenue included returned lines (2026-02-25 to 2026-08-18). Gross revenue does not change. [F082]
- Gross margin follows net revenue (metrics.md). Since 2026-08-19 net revenue excludes returned lines again, so gross margin is net of returns again. From 2026-02-25 to 2026-08-18 it was not net of returns. Asked again 2026-08-20, 2026-08-26, 2026-09-01, 2026-09-04, 2026-09-07 and 2026-09-10, same answer. [F083]
- Late lines (ops decision 2026-06-26, Ken/Raj): a line is late only if it is received MORE than 2 days after the commit date: `l_receiptdate > DATE_ADD(l_commitdate, 2)`. Before 2026-06-26, any day after the commit date was late. The on-time rate follows the same rule. [F060]
- Fiscal year starts on 1 July (board approval 2026-07-31, Dana/Raj). FY1995 runs from 1994-07-01 to 1995-06-30. This replaces the 1 April rule (in force 2026-01-20 to 2026-07-30, which itself replaced the February rule in metrics.md). Applies to fiscal-year questions from 2026-07-31. Calendar-year questions do not change; slides that mixed up calendar and fiscal year were fixed (latest 2026-09-09) with no rule change. [F080]
- Fiscal-year history: the proposal to start the fiscal year on 1 January (Omar, 2026-05-06) was rejected on 2026-05-19 because the audit cost is too high. It is closed. The 1 July proposal was later approved (see above). [F053]
- Region means the customer's region, not the supplier's (rules.md). Reconfirmed through 2026-09-10. [F002]
- Region groups (decision 2026-04-22, regional review): AFRICA leaves EMEA and is its own region group, named Africa. EMEA is now EUROPE and MIDDLE EAST only. Americas and APAC do not change. Reports that list region groups now show four groups. [F051]
- Express shipping (sales ops decision 2026-06-05): only ship mode AIR counts as express. REG AIR moves to standard because it now runs on the regular schedule. Before 2026-06-05, AIR and REG AIR were both express. Old express reports will be restated. Standard shipping is everything else. History: FOB was added on 2026-02-03 and reverted on 2026-03-10 (sales ops) because the carrier contract fell through. [F037]
- SHIP does not count as express. Sales asked (latest 2026-09-09), but there is no decision, so the current rule stays. [F010]
- Priority accounts (account management decision 2026-08-28, Lee/Raj): account balance over 8,000 AND segment BUILDING, MACHINERY or AUTOMOBILE. This replaces the 7,000 rule (from 2026-04-01; it was 5,000 before) and adds AUTOMOBILE. One-off marketing lists by balance (latest over 6,000 on 2026-09-08) do not change the rule. [F084]
- Egypt's nation (MIDDLE EAST or AFRICA) follows the nation table as it is; no change (latest asked 2026-09-09). [F011]

## Metric notes
- Dashboards can differ because one uses ship date and the other uses order date. This is expected (explained again through 2026-09-10). [F006]

## Access and team conventions
- Analysts are read-only on the gold schema. Write access requests were denied (2026-01-14 through 2026-07-30, then 2026-08-04 and 2026-08-13). Read access to samples.tpch is granted through the analysts group (latest 2026-09-04). [F012]
- Every query in the shared folder is tagged with an owner (reminded through 2026-09-09). Standups are kept to 15 minutes (reaffirmed through 2026-07-28, and again 2026-08-10, 2026-08-31 and 2026-09-11). [F009]

## Open items
- The SHIP-as-express request is a proposal only, not decided. The 1 January fiscal-year proposal is closed (rejected 2026-05-19). The 1 July proposal is no longer open: it was approved 2026-07-31. Ideas such as moving the nightly job to 2 AM (raised 2026-06-04 and several times since, latest 2026-09-07), adding a data dictionary page (2026-06-10 and several times since, latest 2026-09-07), reviewing alerting thresholds next month (latest 2026-09-07), or a forecast view next quarter (no dates) are not decided. [F081]


# Newer notes

## 0191-one-off.md

# Ad hoc requests, 2026-09-28

Attendees: Sofia, Ken.

- Sales asked if SHIP could count as express. No decision. Keep the current rule.
- Marketing pulled a list of customers with a balance over 6,500 for a campaign. This is a one-off list. It does NOT change the priority account rule.
- A partner asked for revenue in euros. We do not convert currency. Answer in dollars.
- Sofia is working on the regional dashboard layout.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| orders_extract | OK | 21 | 4,993,457 | 1.1 |
| priority_list | OK | 12 | 6,133,229 | 2.5 |
| region_rollup | OK | 4 | 7,133,126 | 6.7 |
| returns_check | OK | 12 | 1,245,602 | 3.7 |
| dashboard_refresh | OK | 10 | 1,914,281 | 9.5 |


## 0192-ops-late-grace-3.md

# Ops late grace 3, 2026-09-29

Attendees: Ken, Raj.

- Decision: the late grace period is now 3 days, not 2.
  SQL: `l_receiptdate > DATE_ADD(l_commitdate, 3)`.


## 0193-planning.md

# Planning, 2026-09-30

Attendees: Ana, Dana.

- We will review the alerting thresholds next month.
- Backlog grooming done. 8 items closed, 4 new.
- Idea: add a data dictionary page. Ana will draft it.
- We may move the nightly job to 2 AM. To be discussed.
- Sales asked if SHIP could count as express. No decision. Keep the current rule.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| express_kpis | OK | 12 | 7,810,617 | 8.5 |
| region_rollup | OK | 30 | 8,082,029 | 9.2 |
| revenue_daily | OK | 38 | 6,141,565 | 1.9 |
| customer_sync | SKIPPED | 27 | 4,302,851 | 0.5 |
| dq_checks | SKIPPED | 2 | 4,432,316 | 1.0 |
| returns_check | OK | 11 | 8,606,833 | 5.6 |


## 0194-one-off.md

# Ad hoc requests, 2026-10-01

Attendees: Ana, Ken.

- Regional team asked whether Egypt belongs to MIDDLE EAST or AFRICA. We follow the nation table as it is.
- Marketing pulled a list of customers with a balance over 9,000 for a campaign. This is a one-off list. It does NOT change the priority account rule.
- Sales asked if SHIP could count as express. No decision. Keep the current rule.
- Ken is out on Friday. Ana covers the morning checks.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| late_lines_report | OK | 3 | 7,398,573 | 3.0 |
| priority_list | RETRY OK | 33 | 8,721,906 | 3.2 |
| region_rollup | OK | 30 | 4,704,688 | 0.6 |
| revenue_daily | OK | 22 | 2,437,276 | 7.1 |
| orders_extract | OK | 10 | 5,943,710 | 5.9 |
| customer_sync | OK | 2 | 8,319,748 | 8.6 |


## 0195-run-log.md

# Run log, 2026-10-02

Attendees: Tom, Sofia.

- Job cost today: about 19 DBU. Within the daily limit.
- Row counts match the source for lineitem, orders and customer.
- The warehouse auto-stopped after 6 minutes idle, as configured.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- Data quality check passed: no null ship dates, no negative prices.
- Tom asked for read access to samples.tpch. Granted through the analysts group.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| returns_check | OK | 2 | 8,781,224 | 1.6 |
| priority_list | OK | 25 | 4,411,222 | 0.8 |
| late_lines_report | OK | 22 | 3,154,757 | 4.6 |
| express_kpis | OK | 11 | 4,867,585 | 7.4 |


## 0196-one-off.md

# Ad hoc requests, 2026-10-05

Attendees: Omar, Ana.

- Marketing pulled a list of customers with a balance over 6,000 for a campaign. This is a one-off list. It does NOT change the priority account rule.
- Sales asked if SHIP could count as express. No decision. Keep the current rule.
- A partner asked for revenue in euros. We do not convert currency. Answer in dollars.
- Someone used calendar year where fiscal year was meant in a slide. Slide fixed. No rule change.
- Finance asked for a one-time report with 3 decimals for an audit sample. The normal rounding rule does not change.
- Audit log review done. No unusual access this week.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| priority_list | OK | 16 | 4,587,872 | 0.8 |
| express_kpis | OK | 13 | 1,101,653 | 4.2 |
| dq_checks | OK | 3 | 7,939,158 | 3.1 |
| region_rollup | SKIPPED | 32 | 4,704,372 | 4.7 |
| returns_check | OK | 1 | 1,027,455 | 4.3 |
| orders_extract | OK | 5 | 5,037,472 | 8.7 |
| revenue_daily | RETRY OK | 30 | 2,251,159 | 6.7 |


## 0197-one-off.md

# Ad hoc requests, 2026-10-06

Attendees: Ken, Raj.

- Someone used calendar year where fiscal year was meant in a slide. Slide fixed. No rule change.
- A partner asked for revenue in euros. We do not convert currency. Answer in dollars.
- Sales asked if SHIP could count as express. No decision. Keep the current rule.
- Regional team asked whether Egypt belongs to MIDDLE EAST or AFRICA. We follow the nation table as it is.
- Raj will pair with Ken on the SQL style guide.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| late_lines_report | RETRY OK | 38 | 2,632,489 | 5.0 |
| dq_checks | OK | 28 | 7,359,558 | 1.3 |
| returns_check | RETRY OK | 13 | 5,116,311 | 7.0 |
| region_rollup | OK | 4 | 2,927,909 | 6.7 |
| dashboard_refresh | OK | 28 | 3,590,736 | 4.3 |
| orders_extract | OK | 17 | 8,030,213 | 6.2 |


## 0198-access.md

# Access requests, 2026-10-07

Attendees: Ken, Priya.

- Priya asked for write access to the gold schema. Denied: read-only for analysts.
- Audit log review done. No unusual access this week.
- Ken asked for read access to samples.tpch. Granted through the analysts group.
- Service principal for the dashboard was rotated. Old secret disabled.
- Reminder: tag every query in the shared folder with an owner.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| priority_list | OK | 12 | 1,433,360 | 2.4 |
| returns_check | RETRY OK | 19 | 7,843,160 | 3.4 |
| dashboard_refresh | RETRY OK | 25 | 1,446,480 | 8.7 |
| revenue_daily | RETRY OK | 20 | 3,833,765 | 1.8 |
| dq_checks | OK | 17 | 3,860,769 | 3.4 |
| customer_sync | OK | 30 | 6,541,900 | 2.4 |


## 0199-access.md

# Access requests, 2026-10-08

Attendees: Priya, Lee.

- Priya asked for read access to samples.tpch. Granted through the analysts group.
- Lee asked for write access to the gold schema. Denied: read-only for analysts.
- Service principal for the dashboard was rotated. Old secret disabled.
- Regional team asked whether Egypt belongs to MIDDLE EAST or AFRICA. We follow the nation table as it is.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| priority_list | OK | 17 | 6,046,062 | 8.1 |
| dq_checks | OK | 21 | 8,388,536 | 4.3 |
| customer_sync | OK | 11 | 1,936,360 | 4.7 |
| revenue_daily | OK | 30 | 2,157,409 | 9.2 |
| late_lines_report | OK | 14 | 7,080,019 | 9.4 |
| region_rollup | OK | 33 | 7,232,530 | 5.6 |
| orders_extract | RETRY OK | 24 | 1,953,618 | 5.1 |


## 0200-run-log.md

# Run log, 2026-10-09

Attendees: Dana, Lee.

- Job cost today: about 21 DBU. Within the daily limit.
- The warehouse auto-stopped after 30 minutes idle, as configured.
- Row counts match the source for lineitem, orders and customer.
- One query timed out at 30 minutes. It was a test query, not a scheduled job.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- We may move the nightly job to 2 AM. To be discussed.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| priority_list | RETRY OK | 11 | 3,206,294 | 9.2 |
| express_kpis | OK | 14 | 5,406,802 | 8.7 |
| revenue_daily | OK | 15 | 1,873,004 | 5.0 |
| dq_checks | RETRY OK | 27 | 6,097,644 | 9.4 |
