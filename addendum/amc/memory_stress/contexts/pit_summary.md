# Memory summary (notes 0001-0600)

# summary.md

## Business rules and answers
Full rule texts are in `rules.md` and `metrics.md`. The decisions below win where they conflict. Check those files for exact definitions.

- **Net revenue (decision 2027-04-09, Dana, finance, with Omar and Raj):** excludes returned lines: `SUM(l_extendedprice * (1 - l_discount))` over lines with `l_returnflag <> 'R'`. This reverses the 2026-03-27 decision (Dana, Omar), which included returned lines from 2026-03-27 to 2027-04-09. For periods in between, state which rule was used if the difference matters.
- **Gross margin:** follows net revenue (re-asked through 2028-04-06). Since 2027-04-09 it is net of returns. From 2026-03-27 to 2027-04-09 it was not. See metrics.md for the rest of the definition.
- **Rounding of money (decision 2027-12-03, Dana, with Raj):** money is rounded to **whole dollars (0 decimals)**. This replaced the earlier normal money rounding in rules.md. For earlier reports, state which rounding was used if it matters. Finance's 3-decimal audit reports (latest 2028-04-14) were one-time exceptions and did not change the rule.
- **Rounding of rates (decision 2028-01-28, Dana, with Ken):** rates (on-time rate, return rate, shares) are rounded to **3 decimals**, no longer 4. For reports before 2028-01-28, state that 4 decimals were used if it matters.
- **Fiscal year (decision 2027-07-16, board; Dana and Raj):** starts on **1 July**. FY1995 runs 1994-07-01 to 1995-06-30. This replaces the 1 April rule (2026-02-13, Dana), which had replaced the February rule in metrics.md. For earlier reporting, state which start month was used. Keep fiscal and calendar year distinct. Slides that wrongly used calendar year were fixed with no rule change (latest 2028-04-14). Finance's 1 January proposal was rejected on 2026-11-20. A proposal to move the start to 1 October (Dana, Omar, 2027-12-31) is not decided. The 1 July rule stays.
- **Late line / on-time rate (decision 2028-04-07, Ken, operations, with Raj):** grace period is **1 day**. A line is late only if `l_receiptdate > DATE_ADD(l_commitdate, 1)`. Up to 1 day after commit is not late. The on-time rate follows the same rule. This replaces the 3-day rule (2027-09-10, Ken, with Raj), which had replaced the 2-day rule (2026-07-31, Ken, with Raj). For earlier periods, state which grace period was used.
- **Priority accounts (decision 2028-02-25, Lee, account management, with Raj):** a customer needs `c_acctbal > 8000` and a segment of **BUILDING or AUTOMOBILE**. **MACHINERY has left.** This replaces the 2027-02-26 rule (over 8,000; BUILDING, MACHINERY or AUTOMOBILE). Before that the rule was over 7,000 with BUILDING and MACHINERY (2026-05-08), and before that 5,000. For periods before 2028-02-25, state which segment list was used if the difference matters. Marketing's one-off high-balance lists (over 4,000, 6,000, 6,500, 9,000; latest 4,000 on 2028-04-19) never changed the rule.
- **VIP customer (2026-07-03, Lee, with Raj):** `c_mktsegment = 'HOUSEHOLD' AND c_acctbal > 9000`. Stable. A one-off HOUSEHOLD list over 6,000 (2027-06-18) did not change it. Separate from priority accounts.
- **Premium brands (decision 2027-11-19, Ana, product, with Raj):** `p_brand IN ('Brand#11', 'Brand#22', 'Brand#33')`. This adds Brand#33 to the 2026-06-05 rule (Brand#11 and Brand#22). For earlier periods, state which list was used.
- **Large order (decision 2027-08-13, Mia, sales ops, with Raj):** `o_totalprice > 250000`. This replaces 350,000 (2026-09-11), which had replaced 300,000 (2026-01-30). For earlier periods, state which threshold was used. Tom's 2026-07-17 claim of 500,000 was wrong. A report citing 300,000 (2028-03-17) was using the old number; the rule is unchanged at 250,000.
- **Urgent order (2026-04-24, Tom, customer service, with Raj):** `o_orderpriority = '1-URGENT'` only. '2-HIGH' does not count (re-confirmed 2027-04-30).
- **Bulk line (decision 2027-10-22, Ken, with Raj):** `l_quantity >= 48`. This replaces 40 (2027-01-01), which had replaced 45 (2026-02-06). State which threshold was used for earlier periods. Ken's 2026-08-21 proposal of 30 was not adopted.
- **Discounted line (2026-02-20, Priya, pricing):** `l_discount >= 0.08`, final. A dashboard that used 0.05 was a bug, fixed 2027-01-22. No rule change.
- **Small part (decision 2027-05-21, Ana, with Raj):** `p_size <= 5`. This replaces 10 (2026-05-22).
- **Express (decision 2027-11-05, Mia, sales, with Raj):** `l_shipmode IN ('AIR', 'FOB')`. **REG AIR stays standard.** This replaces the 2026-12-18 rule (AIR only). Before that it was AIR and REG AIR. State which rule was used for earlier periods. Sales keeps asking whether SHIP could count as express (latest 2028-04-20). There is no decision, so SHIP stays excluded.
- **Core markets (decision 2027-09-24, Sofia, strategy, with Raj):** customer nations **UNITED STATES, GERMANY and CHINA**. **JAPAN has left.** This replaces the 2026-10-09 list (UNITED STATES, GERMANY, JAPAN, CHINA), which replaced an earlier three-nation list (2026-03-13). State which list was used for earlier periods. Use the **customer's** nation. Marketing's one-off list adding INDIA (2026-10-02) did not change the rule.
- **Region:** always the **customer's** region, not the supplier's (rules.md; re-confirmed 2028-04-12).
- **EMEA grouping (decision 2026-06-19, Sofia, with Dana):** AFRICA is its own region group, **Africa**. EMEA is **EUROPE and MIDDLE EAST only**.
- **AOV:** use the definition in metrics.md (re-asked through 2028-04-19).
- **Top N nations:** order by the metric, break ties by key (re-confirmed 2028-04-12; top 10 is fine).
- **Ship date vs order date:** dashboards that differ often differ only because of this (explained again 2028-04-18). State which date basis is used.
- **Nation and region mapping:** follow the nation table as it is. Egypt stays wherever the table puts it (asked again 2028-04-19). Do not reassign ad hoc.
- **Currency:** no conversion. Report revenue in dollars only, even if a partner asks for euros (latest 2028-04-21).

## Access and security
- Analysts have read-only access to the gold schema. Write requests are denied. Requesters so far: Raj, Omar, Lee, Ken, Dana, Sofia, Tom, Ana, Priya, Mia. Latest denials: Omar (2028-04-13), Lee (2028-04-10), Priya (2028-04-05).
- Read access to `samples.tpch` is granted through the analysts group (latest: Priya 2028-04-13, Mia 2028-04-10, Ana 2028-04-05; everyone who asked was granted).
- The dashboard service principal was rotated and the old secret disabled (latest 2028-04-10).
- The weekly audit log review found no unusual access (latest 2028-04-13).

## Operations
- The warehouse auto-stops when idle (about 20 minutes, as configured; auto-stops after 27 minutes idle on 2028-03-23 and 33 minutes idle on 2028-04-05 were seen, noted as configured).
- There is a daily DBU limit. Observed days were within it.
- Timed-out queries seen so far were test queries, not scheduled jobs (latest 2028-04-20).
- Jobs: revenue_daily, priority_list, region_rollup, late_lines_report, dq_checks, returns_check, express_kpis, orders_extract, customer_sync, dashboard_refresh.
- Status is mostly OK. Occasional SKIPPED or RETRY OK runs occur on many jobs, with no cause noted (latest through 2028-04-21). orders_extract retries were caused by a network blip (latest 2028-04-04). Per-run numbers are routine and not kept.
- Nightly revenue job runs without errors.
- Row counts match the source for lineitem, orders and customer (latest 2028-04-20).
- The data quality check passes (no null ship dates, no negative prices; latest 2028-04-20).
- Housekeeping: tag every query in the shared folder with an owner. Standups are kept to 15 minutes. The sales team demo moved to next Tuesday (latest 2028-04-18). Laptop policy questions go to IT (latest 2028-04-21). Backlog grooming is routine (latest 2028-04-17: 3 closed, 6 new).

## Open ideas (no dates)
- A forecast view is wanted next quarter (restated 2028-04-12).
- A data dictionary page is proposed. The drafter is not settled. Raj was named on 2028-04-17, Omar on 2028-04-04, Priya on 2028-03-16, Mia on 2028-03-01, Tom on 2028-02-11, and others earlier.
- A SQL style guide is in progress, with no fixed owner (pairings vary by note, e.g. Ken with Sofia 2028-04-21, Omar with Priya 2028-04-13, Lee with Ken 2028-04-11).
- Moving the nightly job to 2 AM is under discussion, with no decision (latest 2028-04-17).
- Alerting thresholds will be reviewed next month (restated 2028-04-04).
- The regional dashboard layout is in progress (latest: Sofia 2028-04-18, Raj 2028-04-17, Ken 2028-04-03; many others named earlier).
