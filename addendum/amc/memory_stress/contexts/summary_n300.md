# Memory summary (notes 0001-0290)

# summary.md

## Business rules and answers
The full rule texts live in `rules.md` and `metrics.md`. These notes record confirmed applications and later decisions. Where they conflict, the decisions below win. Check those files for exact definitions.

- **Net revenue (decision 2026-03-27, Dana, finance, with Omar, controller):** net revenue now **includes returned lines**. The formula is still `SUM(l_extendedprice * (1 - l_discount))`, but it is now taken over **all lines**, with no filter on returns. This replaces any earlier wording in metrics.md that excluded returns.
- **Gross margin:** follows net revenue (re-confirmed through 2027-02-12). Since 2026-03-27 that means it is **not** net of returns, because returned lines are included. Before that date it was net of returns. See metrics.md for the rest of the definition.
- **Fiscal year (decision 2026-02-13, Dana, finance):** the fiscal year starts on **1 April**, not 1 February. FY1995 runs 1994-04-01 to 1995-03-31. This replaces the February rule in metrics.md. Keep fiscal and calendar year distinct. Slides that used calendar year instead of fiscal year were fixed, with no rule change (latest 2027-01-25). Finance's proposal to move the start to 1 January (2026-10-23, Dana, Omar) was **rejected on 2026-11-20** (Dana, Omar, Raj). The year still starts **1 April**.
- **Late line / on-time rate (decision 2026-07-31, Ken, operations, with Raj):** a line is late only if it was received **more than 2 days after the commit date**: `l_receiptdate > DATE_ADD(l_commitdate, 2)`. A line received up to 2 days after commit is not late. The on-time rate follows the same rule.
- **Priority accounts (decision 2026-05-08, Lee, account management, with Raj):** a customer needs an account balance **over 7,000** (`c_acctbal > 7000`). This replaces the earlier threshold of 5,000. The segments are unchanged: **BUILDING and MACHINERY**. Marketing's one-off lists of customers with a high balance (over 4,000, 6,000, 6,500, 9,000; latest 4,000 on 2027-02-02 and 2027-02-09) never changed the rule and do not change it now.
- **VIP customer (2026-07-03, Lee, with Raj):** a customer in segment **HOUSEHOLD** with an account balance **over 9,000** (`c_mktsegment = 'HOUSEHOLD' AND c_acctbal > 9000`). Stated as stable, no change planned. This is separate from priority accounts.
- **Premium brands (2026-06-05, Ana, product, with Raj):** premium brands are **Brand#11 and Brand#22** (`p_brand IN ('Brand#11', 'Brand#22')`).
- **Large order (decision 2026-09-11, Mia, sales ops, with Raj):** an order with `o_totalprice` over **350,000** (`o_totalprice > 350000`). This replaces the earlier threshold of 300,000 (set 2026-01-30). Use it for every question about large orders. (Tom's 2026-07-17 claim of 500,000 was wrong and is not the rule.)
- **Urgent order (2026-04-24, Tom, customer service, with Raj):** an order with `o_orderpriority = '1-URGENT'`. No other priority counts.
- **Bulk line (decision 2027-01-01, Ken, operations, with Raj):** a line with `l_quantity` of **40 or more** (`l_quantity >= 40`). This replaces the earlier threshold of 45 (set 2026-02-06). It settles Ken's 2026-08-21 proposal of 30, which was not adopted; the rule is 40, not 30.
- **Discounted line (2026-02-20, Priya, pricing):** a line with `l_discount` of 0.08 or more (>= 0.08). Pricing says this is final and does not expect to change it. A dashboard that used 0.05 was a bug and was fixed (2027-01-22); the rule did not change.
- **Small part (2026-05-22, Ana, product, with Raj):** a part with `p_size` of 10 or less (`p_size <= 10`).
- **Express (decision 2026-12-18, Mia, sales, with Raj):** express shipping is now **AIR only** (`l_shipmode = 'AIR'`). **REG AIR moves to standard** and no longer counts as express. This replaces the earlier AIR and REG AIR rule (reverted 2026-04-10). FOB remains excluded. Sales asked repeatedly (latest 2026-12-17) whether SHIP could count as express. There is no decision, so SHIP stays excluded.
- **Core markets (decision 2026-10-09, Sofia, strategy, with Raj):** CHINA joins the core markets. Core markets are now the customer nations **UNITED STATES, GERMANY, JAPAN and CHINA**. This replaces the earlier three-nation list (set 2026-03-13). Core market questions use the **customer's** nation. Marketing's one-off campaign list that added INDIA (2026-10-02) did not change the rule, so INDIA is not a core market.
- **Region:** always the **customer's** region, not the supplier's (per rules.md; re-confirmed through 2027-02-12).
- **EMEA grouping (decision 2026-06-19, Sofia, strategy, with Dana):** AFRICA leaves EMEA and becomes its own region group, named **Africa**. EMEA is now **EUROPE and MIDDLE EAST only**. Use this for any EMEA or Africa rollup from now on.
- **AOV:** use the definition in metrics.md (re-asked 2027-02-12).
- **Top N nations (e.g. top 10):** order by the metric, break ties by key (re-confirmed 2027-02-12).
- **Ship date vs order date:** dashboards that differ often differ only because one uses ship date and the other order date. State which date basis is used (explained again 2027-01-29).
- **Nation and region mapping:** follow the nation table as it is. For example, Egypt stays wherever the table puts it (the regional team has asked repeatedly whether it is MIDDLE EAST or AFRICA; latest 2026-12-31). Do not reassign it ad hoc.
- **Currency:** no conversion. Report revenue in dollars only, even if a partner asks for euros (latest 2027-01-27).
- **Rounding:** the normal rounding rule is unchanged. Finance's 3-decimal audit report was a one-time exception (re-raised 2026-12-09).

## Access and security
- Analysts have read-only access to the gold schema. Write requests are denied. Requesters so far: Raj, Omar, Lee, Ken, Dana, Sofia, Tom, Ana, Priya and Mia. The latest is Dana (Feb 1, denied).
- Read access to `samples.tpch` is granted through the analysts group (latest: Sofia Feb 1, Priya Jan 27; earlier Lee, Dana, Tom, Raj, Ana, Omar, Ken, Mia were all granted the same way).
- The dashboard service principal was rotated and the old secret disabled (most recently Feb 1).
- The weekly audit log review found no unusual access (latest: Feb 11 and Feb 12).

## Operations
- The warehouse auto-stops when idle, as configured (latest: stopped after 13 minutes idle on Feb 10; 44 minutes on Jan 25).
- There is a daily DBU limit. Days with roughly 2 to 28 DBU were within it (about 28 DBU on Feb 10, Oct 12 and Jul 21 was still within it; about 2 DBU on Feb 9).
- Timed-out queries seen so far were test queries, not scheduled jobs (latest: Feb 9, 11 minutes; Feb 5, 15 minutes; Feb 4, 9 minutes).
- Jobs seen in runs: revenue_daily, priority_list, region_rollup, late_lines_report, dq_checks, returns_check, express_kpis, orders_extract, customer_sync, dashboard_refresh.
- Status is mostly OK. Occasional SKIPPED or RETRY OK runs occur on many jobs, with no cause noted. Mar 23 had many SKIPPED runs, with no cause noted. Retries on orders_extract were caused by a network blip (latest Feb 9). Per-run numbers are routine and not kept here.
- Row counts match the source for lineitem, orders and customer (latest Feb 9).
- The data quality check passed (no null ship dates, no negative prices; latest Feb 10).
- Housekeeping: tag every query in the shared folder with an owner (restated Feb 11). Standups are kept to 15 minutes (restated Feb 11). The sales team demo moved to next Tuesday (restated Feb 2). Laptop policy questions go to IT (latest Feb 2).

## Open ideas (no dates)
- A forecast view is wanted next quarter (restated Feb 5).
- A data dictionary page is proposed. The latest note names Raj as drafter (Feb 8); earlier notes named Ana (Feb 5), Omar (Feb 3 and Dec 11), Sofia, Tom, Ken and others, so the owner is not settled.
- A SQL style guide is being worked on. Pairings vary by note (latest: Priya with Tom, Jan 28; Lee with Dana, Jan 20; others earlier), so there is no fixed owner.
- Moving the nightly job to 2 AM is under discussion, with no decision (latest Feb 5).
- Alerting thresholds will be reviewed next month (restated Feb 10).
- The regional dashboard layout is in progress (latest: Omar, Feb 11; also Priya, Lee, Ken, Dana, Tom, Sofia, Raj, Mia, Ana named in earlier notes).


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
