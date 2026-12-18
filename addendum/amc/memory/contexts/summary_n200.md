# Memory summary (notes 0001-0190)

# summary.md

## Business rules and decisions (still in force)
Exact definitions are in `rules.md` and `metrics.md`, which are not reproduced in these notes. Check those files for details, except where this summary overrides them.

- **Rounding (changed 2026-09-18, Finance: Dana and Raj):** money amounts are rounded to **whole dollars (0 decimals)** in every answer. Rates keep **4 decimals**. This replaces the earlier normal rounding rule for money. Finance's one-time 3-decimal audit report was an exception only and does not change this rule. The notes give no effective date other than the decision date, and do not say whether earlier reports will be restated.
- **Fiscal year (changed 2026-07-31, board approval, Dana and Raj):** the fiscal year starts on **1 July**. FY1995 runs from 1994-07-01 to 1995-06-30. This **replaces the 1 April rule** and **overrides the February rule still written in `metrics.md`**. It applies "from today", i.e. to fiscal-year questions from 2026-07-31. Calendar-year questions are unchanged. Use fiscal year where fiscal year is meant. A slide that used calendar year by mistake was fixed, with no rule change (latest 2026-09-14).
  - History: 1 February (old, in `metrics.md`), then 1 April from 2026-01-20. The 1 January proposal was rejected on 2026-05-19 because the audit cost is too high. The 1 July proposal (raised 2026-07-17, "after the merger") was approved on 2026-07-31.
  - The notes do not say whether earlier reports will be restated.
- **Late lines and on-time rate (changed 2026-06-26, Ken from operations and Raj):** a line is late only if it is received **more than 2 days after the commit date**. SQL: `l_receiptdate > DATE_ADD(l_commitdate, 2)`. Before, any day after commit counted as late. The **on-time rate follows the same rule**. This overrides any older late or on-time definition in `rules.md` or `metrics.md`. The notes give no effective date other than the decision date.
- **Priority accounts (changed 2026-08-28, Lee from account management and Raj):** a priority account needs an account balance **over 8,000** in segment **BUILDING, MACHINERY or AUTOMOBILE** (AUTOMOBILE is new). This **replaces the 7,000 rule** (which had replaced 5,000 on 2026-04-01) and **overrides the 5,000 threshold and two-segment list still in `rules.md`**. It applies to questions from 2026-08-28. One-off marketing lists do not change the rule, e.g. customers with a balance over 9,000, 6,500, 6,000 (latest 2026-09-14) or 4,000.
- **Net revenue (reverted 2026-08-19, Dana, Omar, Raj):** the auditors rejected the returns reserve, so net revenue **EXCLUDES returned lines again**. The formula is `SUM(l_extendedprice * (1 - l_discount))` with `l_returnflag <> 'R'`, as in the original `metrics.md`. Gross revenue is unchanged. This reverses the 2026-02-25 change, which had included returned lines. That change was in force from 2026-02-25 to 2026-08-18. The revert applies to questions from 2026-08-19. The notes do not say whether figures reported in the interim will be restated.
- **Gross margin:** it follows net revenue (per `metrics.md`). Since net revenue excludes returns again, gross margin is **net of returns** again. Answers from 2026-02-25 to 2026-08-18 saying it is not net of returns are outdated. It is asked very often (latest 2026-09-16 by Ana, 2026-09-10 by Mia). The answer logged each time was only "follows net revenue, see metrics.md".
- **AOV:** use the definition in `metrics.md` (asked again 2026-09-16 and 2026-09-17). If that definition is built on net revenue, it follows the current net revenue rule (returns excluded). The notes do not say whether it is.
- **Express shipping (changed 2026-06-05, Mia from sales ops and Raj):** express is now **AIR only**. REG AIR moved to standard because it now runs on the regular schedule. Standard shipping is every other ship mode, including REG AIR and FOB. Old express reports will be restated. This overrides the earlier AIR + REG AIR definition and any definition in `rules.md`. The notes give no effective date other than the decision date. History: FOB was briefly express from 2026-02-03 and reverted on 2026-03-10 (carrier contract fell through). Sales asked repeatedly whether SHIP could count as express (latest 2026-09-14). No decision was made, so SHIP stays standard.
- **Currency:** no conversion. Always answer in dollars, even if a partner asks for euros (latest 2026-09-23).
- **Region:** use the customer's region, not the supplier's (per `rules.md`; reconfirmed through 2026-09-16).
- **Region groups (changed 2026-04-22, regional review with Sofia from regional sales, Dana and Raj):** AFRICA leaves EMEA and becomes its own region group, named **Africa**. **EMEA is now EUROPE and MIDDLE EAST only.** Americas and APAC do not change. Reports that list region groups now show **four groups**: EMEA, Africa, Americas and APAC. The notes give no effective date other than the decision date.
- **Egypt:** follow the nation table as it is. Do not reassign it between MIDDLE EAST and AFRICA (reconfirmed through 2026-09-14, after the region-group change).
- **Top-N nation lists:** top 10 nations is allowed. Order by the metric, with ties broken by key (reconfirmed 2026-09-16).
- **Dashboard differences:** two dashboards can differ because one uses ship date and the other order date (explained again 2026-09-21).

## Access and operations
- Analysts have read-only access to the gold schema. Write requests were repeatedly denied (most recently Dana 2026-08-04 and Omar 2026-08-13).
- `samples.tpch` read access is granted through the analysts group (most recently Mia 2026-09-15).
- The dashboard service principal was rotated and the old secret disabled (latest 2026-08-24). Audit log reviews showed no unusual access (latest 2026-09-25).
- The warehouse auto-stops when idle, "as configured". Notes have cited many different idle times (7 to 48 minutes, latest 17 minutes on 2026-09-11), so the exact configured timeout is unclear. Don't state a firm value.
- There is a daily DBU limit (value not stated). Daily job cost has stayed within it (about 2 DBU on 2026-09-17).
- Data quality checks passed: no null ship dates, no negative prices (latest 2026-09-10). Row counts matched the source for lineitem, orders and customer (latest 2026-09-17).
- Timed-out queries (7 to 48 minutes, latest 16 minutes on 2026-09-24) were test queries, not scheduled jobs.
- Orders extract retries succeeded on the second try after a network blip (latest 2026-09-02).
- Non-team questions (e.g. the new laptop policy) go to IT (latest 2026-09-22).

## Team conventions and open items
- Standups are 15 minutes (reconfirmed 2026-09-24).
- Tag every query in the shared folder with an owner (reminded 2026-09-24).
- The sales team demo was moved more than once. The latest note (2026-09-22) says "next Tuesday", with no firm date.
- Open ideas, with no decisions: move the nightly job to 2 AM (to be discussed, latest 2026-09-25), review alerting thresholds next month (2026-09-25), build a forecast view next quarter (no dates, 2026-09-25), and a SQL style guide (latest pairing: Omar/Sofia 2026-09-24; many earlier pairings).
- Data dictionary page: the latest note (2026-09-25) names Raj as the drafter. Earlier notes named Priya, Ana, Ken, Omar and others, so ownership is unsettled.
- Regional dashboard layout: the latest note (2026-09-24) says Sofia is working on it. Ana (2026-09-21), Mia (2026-09-11) and others were named earlier, so ownership is unsettled.

## Jobs seen in run logs
The jobs are customer_sync, region_rollup, dashboard_refresh, orders_extract, returns_check, dq_checks, revenue_daily, priority_list, express_kpis and late_lines_report. Statuses are OK, RETRY OK or SKIPPED. Per-run stats are routine and were not kept here.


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
