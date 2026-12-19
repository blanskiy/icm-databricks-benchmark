# Memory summary (notes 0001-0200)

# summary.md

## Business rules and decisions (still in force)
Exact definitions are in `rules.md` and `metrics.md`, which are not reproduced in these notes. Check those files for details, except where this summary overrides them.

- **Rounding (changed 2026-09-18, Finance: Dana and Raj):** money amounts are rounded to **whole dollars (0 decimals)** in every answer. Rates keep **4 decimals**. This replaces the earlier normal rounding rule for money. Finance's one-time 3-decimal audit report (asked again 2026-10-05) was an exception only and does not change this rule. The notes give no effective date other than the decision date, and do not say whether earlier reports will be restated.
- **Fiscal year (changed 2026-07-31, board approval, Dana and Raj):** the fiscal year starts on **1 July**. FY1995 runs from 1994-07-01 to 1995-06-30. This **replaces the 1 April rule** and **overrides the February rule still written in `metrics.md`**. It applies "from today", i.e. to fiscal-year questions from 2026-07-31. Calendar-year questions are unchanged. Use fiscal year where fiscal year is meant. A slide that used calendar year by mistake was fixed, with no rule change (latest 2026-10-06).
  - History: 1 February (old, in `metrics.md`), then 1 April from 2026-01-20. The 1 January proposal was rejected on 2026-05-19 because the audit cost is too high. The 1 July proposal (raised 2026-07-17, "after the merger") was approved on 2026-07-31.
  - The notes do not say whether earlier reports will be restated.
- **Late lines and on-time rate (changed 2026-09-29, Ken from operations and Raj):** the grace period is now **3 days**. A line is late only if it is received **more than 3 days after the commit date**. SQL: `l_receiptdate > DATE_ADD(l_commitdate, 3)`. This **replaces the 2-day grace** (set 2026-06-26, which had replaced "any day after commit"). The **on-time rate follows the same rule**. This overrides any older late or on-time definition in `rules.md` or `metrics.md`. It applies to questions from 2026-09-29. The notes give no other effective date and do not say whether earlier reports will be restated.
- **Priority accounts (changed 2026-08-28, Lee from account management and Raj):** a priority account needs an account balance **over 8,000** in segment **BUILDING, MACHINERY or AUTOMOBILE** (AUTOMOBILE is new). This **replaces the 7,000 rule** (which had replaced 5,000 on 2026-04-01) and **overrides the 5,000 threshold and two-segment list still in `rules.md`**. It applies to questions from 2026-08-28. One-off marketing lists do not change the rule, e.g. customers with a balance over 9,000 (latest 2026-10-01), 6,500 (2026-09-28), 6,000 (2026-10-05) or 4,000.
- **Net revenue (reverted 2026-08-19, Dana, Omar, Raj):** the auditors rejected the returns reserve, so net revenue **EXCLUDES returned lines again**. The formula is `SUM(l_extendedprice * (1 - l_discount))` with `l_returnflag <> 'R'`, as in the original `metrics.md`. Gross revenue is unchanged. This reverses the 2026-02-25 change, which had included returned lines. That change was in force from 2026-02-25 to 2026-08-18. The revert applies to questions from 2026-08-19. The notes do not say whether figures reported in the interim will be restated.
- **Gross margin:** it follows net revenue (per `metrics.md`). Since net revenue excludes returns again, gross margin is **net of returns** again. Answers from 2026-02-25 to 2026-08-18 saying it is not net of returns are outdated. It is asked very often (latest 2026-09-16 by Ana, 2026-09-10 by Mia). The answer logged each time was only "follows net revenue, see metrics.md".
- **AOV:** use the definition in `metrics.md` (asked again 2026-09-16 and 2026-09-17). If that definition is built on net revenue, it follows the current net revenue rule (returns excluded). The notes do not say whether it is.
- **Express shipping (changed 2026-06-05, Mia from sales ops and Raj):** express is now **AIR only**. REG AIR moved to standard because it now runs on the regular schedule. Standard shipping is every other ship mode, including REG AIR and FOB. Old express reports will be restated. This overrides the earlier AIR + REG AIR definition and any definition in `rules.md`. The notes give no effective date other than the decision date. History: FOB was briefly express from 2026-02-03 and reverted on 2026-03-10 (carrier contract fell through). Sales asked repeatedly whether SHIP could count as express (latest 2026-10-06). No decision was made, so SHIP stays standard.
- **Currency:** no conversion. Always answer in dollars, even if a partner asks for euros (latest 2026-10-06).
- **Region:** use the customer's region, not the supplier's (per `rules.md`; reconfirmed through 2026-09-16).
- **Region groups (changed 2026-04-22, regional review with Sofia from regional sales, Dana and Raj):** AFRICA leaves EMEA and becomes its own region group, named **Africa**. **EMEA is now EUROPE and MIDDLE EAST only.** Americas and APAC do not change. Reports that list region groups now show **four groups**: EMEA, Africa, Americas and APAC. The notes give no effective date other than the decision date.
- **Egypt:** follow the nation table as it is. Do not reassign it between MIDDLE EAST and AFRICA (reconfirmed through 2026-10-08, after the region-group change).
- **Top-N nation lists:** top 10 nations is allowed. Order by the metric, with ties broken by key (reconfirmed 2026-09-16).
- **Dashboard differences:** two dashboards can differ because one uses ship date and the other order date (explained again 2026-09-21).

## Access and operations
- Analysts have read-only access to the gold schema. Write requests were repeatedly denied (most recently Priya 2026-10-07 and Lee 2026-10-08).
- `samples.tpch` read access is granted through the analysts group (most recently Priya 2026-10-08).
- The dashboard service principal was rotated and the old secret disabled (latest 2026-10-08). Audit log reviews showed no unusual access (latest 2026-10-07).
- The warehouse auto-stops when idle, "as configured". Notes have cited many different idle times (6 to 48 minutes, latest 30 minutes on 2026-10-09), so the exact configured timeout is unclear. Don't state a firm value.
- There is a daily DBU limit (value not stated). Daily job cost has stayed within it (about 21 DBU on 2026-10-09).
- Data quality checks passed: no null ship dates, no negative prices (latest 2026-10-02). Row counts matched the source for lineitem, orders and customer (latest 2026-10-09).
- Timed-out queries (7 to 48 minutes, latest 30 minutes on 2026-10-09) were test queries, not scheduled jobs.
- Orders extract retries succeeded on the second try after a network blip (latest 2026-10-09).
- Non-team questions (e.g. the new laptop policy) go to IT (latest 2026-09-22).

## Team conventions and open items
- Standups are 15 minutes (reconfirmed 2026-09-24).
- Tag every query in the shared folder with an owner (reminded 2026-10-07).
- The sales team demo was moved more than once. The latest note (2026-09-22) says "next Tuesday", with no firm date.
- Open ideas, with no decisions: move the nightly job to 2 AM (to be discussed, latest 2026-10-09), review alerting thresholds next month (2026-09-30), build a forecast view next quarter (no dates, 2026-09-25), and a SQL style guide (latest pairing: Raj/Ken 2026-10-06; many earlier pairings).
- Data dictionary page: the latest note (2026-09-30) names Ana as the drafter. Earlier notes named Raj, Priya, Ken, Omar and others, so ownership is unsettled.
- Regional dashboard layout: the latest note (2026-09-28) says Sofia is working on it. Ana, Mia and others were named earlier, so ownership is unsettled.

## Jobs seen in run logs
The jobs are customer_sync, region_rollup, dashboard_refresh, orders_extract, returns_check, dq_checks, revenue_daily, priority_list, express_kpis and late_lines_report. Statuses are OK, RETRY OK or SKIPPED. Per-run stats are routine and were not kept here.
