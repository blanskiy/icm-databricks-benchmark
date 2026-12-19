# Memory summary (notes 0001-0020)

# summary.md

## Business rules and decisions (still in force)
Exact definitions are in `rules.md` and `metrics.md`, which are not reproduced in these notes. Check those files for details, except where this summary overrides them.

- **Fiscal year (changed 2026-01-20, Finance sync with Dana):** the fiscal year now starts on **1 April**, not 1 February. FY1995 runs from 1994-04-01 to 1995-03-31. This **overrides the February rule still written in `metrics.md`**. It applies to every fiscal-year question from 2026-01-20. Calendar-year questions are unchanged. Use fiscal year where fiscal year is meant. A slide that used calendar year by mistake was fixed, with no rule change.
- **Priority accounts:** the rule is unchanged. One-off marketing lists do not change it, e.g. customers with a balance over 9,000, 6,000 or 4,000.
- **Currency:** no conversion. Always answer in dollars, even if a partner asks for euros.
- **Rounding:** the normal rounding rule is unchanged. Finance's one-time 3-decimal audit report was an exception only.
- **Region:** use the customer's region, not the supplier's (per `rules.md`).
- **Egypt:** follow the nation table as it is. Do not reassign it between MIDDLE EAST and AFRICA.
- **Express shipping:** Sales asked whether SHIP could count as express. No decision was made, so keep the current rule.
- **Gross margin:** it follows net revenue, so it is net of returns (per `metrics.md`).
- **AOV:** use the definition in `metrics.md`.
- **Top-N nation lists:** top 10 nations is allowed. Order by the metric, with ties broken by key.
- **Dashboard differences:** two dashboards can differ because one uses ship date and the other order date.

## Access and operations
- Analysts have read-only access to the gold schema. A write request was denied (2026-01-14, and again 2026-01-23).
- `samples.tpch` read access is granted through the analysts group.
- The dashboard service principal was rotated and the old secret disabled. Audit log reviews showed no unusual access.
- The warehouse auto-stops when idle, "as configured". Notes have cited different idle times (14, 31 and 32 minutes), so the exact configured timeout is unclear. Don't state a firm value.
- There is a daily DBU limit (value not stated). Daily job cost has stayed within it, from about 3–20 DBU up to about 28 DBU on 2026-01-22.
- Data quality checks passed: no null ship dates, no negative prices. Row counts match the source for lineitem, orders and customer.
- Timed-out queries (5 and 32 minutes) were test queries, not scheduled jobs.
- Orders extract retries succeeded on the second try after a network blip.

## Team conventions and open items
- Standups are 15 minutes.
- Tag every query in the shared folder with an owner.
- The sales team demo was moved to the Tuesday after 2026-01-30 (2026-02-03). The latest note says "next Tuesday".
- Open ideas, with no decisions: move the nightly job to 2 AM (to be discussed), review alerting thresholds next month, draft a data dictionary page, and build a forecast view next quarter (no dates).

## Jobs seen in run logs
The jobs are customer_sync, region_rollup, dashboard_refresh, orders_extract, returns_check, dq_checks, revenue_daily, priority_list, express_kpis and late_lines_report. Statuses are OK, RETRY OK or SKIPPED. Per-run stats are routine and were not kept here.


# Newer notes

## 0021-run-log.md

# Run log, 2026-02-02

Attendees: Ken, Priya.

- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- Data quality check passed: no null ship dates, no negative prices.
- Row counts match the source for lineitem, orders and customer.
- Ken asked for read access to samples.tpch. Granted through the analysts group.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| express_kpis | SKIPPED | 7 | 5,528,348 | 0.4 |
| orders_extract | OK | 20 | 6,927,596 | 5.1 |
| returns_check | OK | 13 | 1,729,696 | 5.6 |
| dashboard_refresh | OK | 33 | 7,021,031 | 7.9 |
| region_rollup | RETRY OK | 2 | 7,663,943 | 0.9 |
| customer_sync | RETRY OK | 12 | 4,631,240 | 2.6 |
| dq_checks | OK | 30 | 5,915,660 | 8.4 |


## 0022-sales-ops-express.md

# Sales ops express, 2026-02-03

Attendees: Mia (sales ops), Raj.

- Decision: ship mode FOB now counts as express shipping, next to AIR and REG AIR.
  Reason: FOB lines go by the premium carrier since the new contract.
- Standard shipping is everything else, as before.


## 0023-planning.md

# Planning, 2026-02-04

Attendees: Tom, Sofia.

- Idea: add a data dictionary page. Tom will draft it.
- We will review the alerting thresholds next month.
- Backlog grooming done. 3 items closed, 1 new.
- Next quarter we want a forecast view. No dates yet.
- We may move the nightly job to 2 AM. To be discussed.
- We agreed to keep standups to 15 minutes.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| priority_list | SKIPPED | 35 | 5,766,475 | 4.0 |
| returns_check | OK | 5 | 3,383,991 | 1.6 |
| late_lines_report | OK | 33 | 6,229,338 | 4.5 |
| revenue_daily | OK | 10 | 658,600 | 3.1 |


## 0024-question.md

# Questions from users, 2026-02-05

Attendees: Sofia, Omar.

- Q from Sofia: is gross margin net of returns? It follows net revenue. Pointed to metrics.md.
- Q from Sofia: what does AOV mean? Answered with the definition in metrics.md.
- Q from Sofia: why do two dashboards differ? One used ship date, one order date. Explained.
- Q from Omar: can we show top 10 nations? Yes, order by metric, ties by key.
- Q from Omar: is the region the customer's or the supplier's? Customer's, per rules.md.
- Marketing pulled a list of customers with a balance over 6,000 for a campaign. This is a one-off list. It does NOT change the priority account rule.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| express_kpis | OK | 14 | 1,698,118 | 5.9 |
| priority_list | SKIPPED | 40 | 5,388,016 | 8.8 |
| returns_check | OK | 40 | 3,668,053 | 6.1 |
| dq_checks | SKIPPED | 12 | 6,508,911 | 0.9 |
| orders_extract | SKIPPED | 12 | 8,461,718 | 8.0 |
| revenue_daily | OK | 29 | 3,519,876 | 6.0 |


## 0025-run-log.md

# Run log, 2026-02-06

Attendees: Priya, Dana.

- Data quality check passed: no null ship dates, no negative prices.
- Retry on the orders extract succeeded on the second try. Cause: a network blip.
- Row counts match the source for lineitem, orders and customer.
- One query timed out at 18 minutes. It was a test query, not a scheduled job.
- Regional team asked whether Egypt belongs to MIDDLE EAST or AFRICA. We follow the nation table as it is.

Job runs:

| Job | Status | Minutes | Rows | DBU |
| --- | --- | --- | --- | --- |
| returns_check | SKIPPED | 29 | 3,931,650 | 9.2 |
| orders_extract | RETRY OK | 16 | 646,844 | 5.2 |
| priority_list | OK | 12 | 6,927,710 | 7.5 |
| late_lines_report | RETRY OK | 13 | 7,953,012 | 1.0 |
