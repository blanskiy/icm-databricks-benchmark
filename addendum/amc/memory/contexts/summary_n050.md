# Memory summary (notes 0001-0040)

# summary.md

## Business rules and decisions (still in force)
Exact definitions are in `rules.md` and `metrics.md`, which are not reproduced in these notes. Check those files for details, except where this summary overrides them.

- **Net revenue (changed 2026-02-25, Finance: Dana, Omar the controller, Raj):** net revenue now **includes returned lines**. Returns are booked as a separate reserve, so the metric **no longer filters out `l_returnflag = 'R'`**. The formula is `SUM(l_extendedprice * (1 - l_discount))` over **all** lines. Gross revenue is unchanged. This **overrides any returns exclusion still written in `metrics.md`** and applies to questions from 2026-02-25.
- **Gross margin:** it still follows net revenue (per `metrics.md`). Because net revenue now includes returned lines, gross margin is **no longer net of returns**. Earlier answers saying it is net of returns are outdated.
- **AOV:** use the definition in `metrics.md`. If that definition is built on net revenue, the 2026-02-25 net revenue change applies to it too. The notes do not say whether it is.
- **Fiscal year (changed 2026-01-20, Finance sync with Dana):** the fiscal year starts on **1 April**, not 1 February. FY1995 runs from 1994-04-01 to 1995-03-31. This **overrides the February rule still written in `metrics.md`**. It applies to every fiscal-year question from 2026-01-20. Calendar-year questions are unchanged. Use fiscal year where fiscal year is meant. A slide that used calendar year by mistake was fixed, with no rule change.
- **Express shipping (changed 2026-02-03, Mia from sales ops and Raj):** ship mode **FOB now counts as express**, together with **AIR** and **REG AIR**. Reason: FOB lines go by the premium carrier since the new contract. Standard shipping is every other ship mode. This overrides any older express definition in `rules.md` or `metrics.md`. Sales asked more than once whether SHIP could count as express. No decision was made, so SHIP stays standard.
- **Priority accounts:** the rule is unchanged. One-off marketing lists do not change it, e.g. customers with a balance over 9,000, 6,000 or 4,000.
- **Currency:** no conversion. Always answer in dollars, even if a partner asks for euros.
- **Rounding:** the normal rounding rule is unchanged. Finance's one-time 3-decimal audit report was an exception only.
- **Region:** use the customer's region, not the supplier's (per `rules.md`).
- **Egypt:** follow the nation table as it is. Do not reassign it between MIDDLE EAST and AFRICA (reconfirmed 2026-02-16).
- **Top-N nation lists:** top 10 nations is allowed. Order by the metric, with ties broken by key.
- **Dashboard differences:** two dashboards can differ because one uses ship date and the other order date.

## Access and operations
- Analysts have read-only access to the gold schema. Write requests were repeatedly denied (most recently 2026-02-19, 2026-02-20 and 2026-02-23).
- `samples.tpch` read access is granted through the analysts group.
- The dashboard service principal was rotated and the old secret disabled. Audit log reviews showed no unusual access.
- The warehouse auto-stops when idle, "as configured". Notes have cited different idle times (14, 31 and 32 minutes), so the exact configured timeout is unclear. Don't state a firm value.
- There is a daily DBU limit (value not stated). Daily job cost has stayed within it.
- Data quality checks passed: no null ship dates, no negative prices. Row counts match the source for lineitem, orders and customer.
- Timed-out queries were test queries, not scheduled jobs.
- Orders extract retries succeeded on the second try after a network blip.

## Team conventions and open items
- Standups are 15 minutes.
- Tag every query in the shared folder with an owner.
- The sales team demo was moved more than once. The latest note (2026-02-17) says "next Tuesday", with no firm date.
- Open ideas, with no decisions: move the nightly job to 2 AM (to be discussed), review alerting thresholds next month, draft a data dictionary page (owner named as Tom in one note and Raj in another), build a forecast view next quarter (no dates), and a SQL style guide (Tom/Ana and Ken/Mia pairing).

## Jobs seen in run logs
The jobs are customer_sync, region_rollup, dashboard_refresh, orders_extract, returns_check, dq_checks, revenue_daily, priority_list, express_kpis and late_lines_report. Statuses are OK, RETRY OK or SKIPPED. Per-run stats are routine and were not kept here.


# Newer notes

## 0041-question.md

# Questions from users, 2026-03-02

Attendees: Lee, Sofia.

- Q from Sofia: can we show top 10 nations? Yes, order by metric, ties by key.
- Q from Lee: why do two dashboards differ? One used ship date, one order date. Explained.
- Q from Sofia: is the region the customer's or the supplier's? Customer's, per rules.md.
- Backlog grooming done. 4 items closed, 2 new.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| express_kpis | OK | 11 | 6,266,208 | 3.4 |
| dashboard_refresh | SKIPPED | 38 | 3,004,898 | 8.2 |
| revenue_daily | RETRY OK | 1 | 7,127,714 | 2.4 |
| orders_extract | RETRY OK | 33 | 4,917,536 | 2.6 |


## 0042-run-log.md

# Run log, 2026-03-03

Attendees: Raj, Mia.

- The warehouse auto-stopped after 25 minutes idle, as configured.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- Job cost today: about 5 DBU. Within the daily limit.
- A partner asked for revenue in euros. We do not convert currency. Answer in dollars.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| orders_extract | SKIPPED | 21 | 2,392,994 | 5.5 |
| dashboard_refresh | SKIPPED | 1 | 8,018,685 | 6.7 |
| returns_check | RETRY OK | 11 | 5,350,984 | 7.2 |
| region_rollup | OK | 40 | 1,187,390 | 1.7 |


## 0043-standup.md

# Standup, 2026-03-04

Attendees: Lee, Priya.

- Reminder: tag every query in the shared folder with an owner.
- We agreed to keep standups to 15 minutes.
- Lee is working on the regional dashboard layout.
- Priya is out on Friday. Lee covers the morning checks.
- Q from Priya: is the region the customer's or the supplier's? Customer's, per rules.md.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| late_lines_report | SKIPPED | 2 | 8,859,041 | 4.8 |
| customer_sync | OK | 40 | 1,726,239 | 5.5 |
| region_rollup | OK | 24 | 7,342,345 | 3.0 |
| express_kpis | SKIPPED | 6 | 6,803,365 | 1.6 |
| revenue_daily | OK | 9 | 588,558 | 3.4 |


## 0044-run-log.md

# Run log, 2026-03-05

Attendees: Priya, Tom.

- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- Nightly revenue job ran in 11 minutes. 2238371 rows written. No errors.
- The warehouse auto-stopped after 11 minutes idle, as configured.
- Job cost today: about 6 DBU. Within the daily limit.
- One query timed out at 11 minutes. It was a test query, not a scheduled job.
- Regional team asked whether Egypt belongs to MIDDLE EAST or AFRICA. We follow the nation table as it is.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| priority_list | OK | 6 | 1,204,497 | 6.1 |
| dq_checks | OK | 11 | 1,662,489 | 7.0 |
| dashboard_refresh | RETRY OK | 40 | 4,025,367 | 8.7 |
| late_lines_report | OK | 3 | 6,008,785 | 0.9 |
| returns_check | OK | 13 | 2,818,374 | 4.5 |
| customer_sync | OK | 18 | 8,165,978 | 9.4 |
| revenue_daily | RETRY OK | 10 | 3,692,433 | 7.2 |


## 0045-one-off.md

# Ad hoc requests, 2026-03-06

Attendees: Mia, Dana.

- Sales asked if SHIP could count as express. No decision. Keep the current rule.
- Someone used calendar year where fiscal year was meant in a slide. Slide fixed. No rule change.
- Finance asked for a one-time report with 3 decimals for an audit sample. The normal rounding rule does not change.
- Marketing pulled a list of customers with a balance over 4,000 for a campaign. This is a one-off list. It does NOT change the priority account rule.
- A partner asked for revenue in euros. We do not convert currency. Answer in dollars.
- Backlog grooming done. 4 items closed, 5 new.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| express_kpis | SKIPPED | 10 | 8,060,612 | 6.1 |
| region_rollup | RETRY OK | 19 | 7,362,294 | 9.3 |
| returns_check | OK | 21 | 8,484,404 | 9.0 |
| revenue_daily | OK | 6 | 3,081,417 | 1.4 |
| orders_extract | OK | 28 | 6,888,532 | 8.8 |
| dq_checks | OK | 34 | 1,924,303 | 8.0 |


## 0046-access.md

# Access requests, 2026-03-09

Attendees: Dana, Ana.

- Ana asked for write access to the gold schema. Denied: read-only for analysts.
- Service principal for the dashboard was rotated. Old secret disabled.
- Audit log review done. No unusual access this week.
- Dana asked for read access to samples.tpch. Granted through the analysts group.
- The warehouse auto-stopped after 46 minutes idle, as configured.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| priority_list | RETRY OK | 30 | 5,109,090 | 1.2 |
| late_lines_report | SKIPPED | 16 | 2,378,591 | 1.1 |
| revenue_daily | OK | 9 | 6,905,892 | 0.9 |
| express_kpis | SKIPPED | 13 | 8,521,449 | 7.4 |


## 0047-sales-ops-express-revert.md

# Sales ops express revert, 2026-03-10

Attendees: Mia, Raj.

- The FOB change from note 0022 is reverted. The carrier contract fell through.
- Express shipping is back to AIR and REG AIR only.


## 0048-question.md

# Questions from users, 2026-03-11

Attendees: Ana, Priya.

- Q from Priya: can we show top 10 nations? Yes, order by metric, ties by key.
- Q from Ana: what does AOV mean? Answered with the definition in metrics.md.
- Q from Ana: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Q from Priya: is the region the customer's or the supplier's? Customer's, per rules.md.
- Q from Ana: why do two dashboards differ? One used ship date, one order date. Explained.
- Ana asked for read access to samples.tpch. Granted through the analysts group.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| customer_sync | SKIPPED | 18 | 6,049,040 | 8.3 |
| dq_checks | OK | 5 | 4,103,222 | 2.4 |
| revenue_daily | OK | 38 | 26,309 | 8.3 |
| priority_list | OK | 16 | 7,825,634 | 7.3 |
| express_kpis | OK | 25 | 322,416 | 6.5 |
| orders_extract | SKIPPED | 12 | 1,407,004 | 3.5 |
| late_lines_report | OK | 32 | 2,893,661 | 7.0 |


## 0049-access.md

# Access requests, 2026-03-12

Attendees: Ana, Tom.

- Tom asked for write access to the gold schema. Denied: read-only for analysts.
- Service principal for the dashboard was rotated. Old secret disabled.
- Audit log review done. No unusual access this week.
- Finance asked for a one-time report with 3 decimals for an audit sample. The normal rounding rule does not change.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dq_checks | OK | 19 | 6,126,012 | 6.1 |
| priority_list | OK | 34 | 3,607,633 | 4.9 |
| express_kpis | OK | 8 | 5,754,738 | 2.1 |
| revenue_daily | OK | 40 | 8,094,940 | 6.3 |
| region_rollup | SKIPPED | 23 | 3,655,718 | 6.8 |
| late_lines_report | SKIPPED | 2 | 1,931,595 | 2.8 |
| dashboard_refresh | RETRY OK | 5 | 3,625,962 | 8.8 |


## 0050-standup.md

# Standup, 2026-03-13

Attendees: Sofia, Omar.

- Sofia asked about the new laptop policy. Not our topic; sent to IT.
- Omar is out on Friday. Sofia covers the morning checks.
- Omar will pair with Sofia on the SQL style guide.
- Sofia is working on the regional dashboard layout.
- A partner asked for revenue in euros. We do not convert currency. Answer in dollars.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| dq_checks | OK | 17 | 2,158,050 | 5.3 |
| late_lines_report | SKIPPED | 10 | 4,797,305 | 7.4 |
| returns_check | OK | 14 | 7,819,442 | 7.3 |
| priority_list | SKIPPED | 30 | 3,796,630 | 7.1 |
| region_rollup | RETRY OK | 22 | 5,384,719 | 3.6 |
| orders_extract | RETRY OK | 40 | 3,454,164 | 4.4 |
