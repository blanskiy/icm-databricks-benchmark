# Memory checkpoint (approved state of notes 0001-0020)

# Checkpoint

## Business rules in force
- Currency: we do not convert currency. Answer revenue in dollars, even if a partner asks for euros. [F001]
- Fiscal year starts on 1 April, not 1 February (decided 2026-01-20, finance sync). FY1995 runs from 1994-04-01 to 1995-03-31. This replaces the February rule in metrics.md and applies to every fiscal-year question from 2026-01-20. Calendar-year questions do not change. [F016]
- Region means the customer's region, not the supplier's (rules.md). [F002]
- Priority account rule is unchanged. One-off marketing lists by balance (over 9,000, over 6,000, over 4,000) do not change it. [F003]
- Rounding: the normal rounding rule is unchanged. One-time 3-decimal audit reports for finance are exceptions only. [F004]
- Gross margin follows net revenue, so it is net of returns (metrics.md). [F005]
- SHIP does not count as express. Sales asked, but there is no decision, so the current rule stays. [F010]
- Egypt's region (MIDDLE EAST or AFRICA) follows the nation table as it is. [F011]

## Metric notes
- Dashboards can differ because one uses ship date and the other uses order date. This is expected. [F006]

## Access and team conventions
- Analysts are read-only on the gold schema. Write access requests were denied (2026-01-14 and 2026-01-23). [F012]
- Every query in the shared folder is tagged with an owner. Standups are kept to 15 minutes. [F009]

## Open items
- No pending decisions. The SHIP-as-express request is a proposal only.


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
