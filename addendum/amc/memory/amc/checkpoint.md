# Checkpoint

## Business rules in force
- Currency: we do not convert currency. Answer revenue in dollars, even if a partner asks for euros (asked again 2026-03-17, 2026-03-25, 2026-04-24, 2026-05-01, 2026-05-11, 2026-05-15, 2026-05-25, 2026-05-28, 2026-06-08, 2026-06-29 and 2026-06-30; also 2026-07-22, 2026-08-06, 2026-08-17 and 2026-08-20). [F001]
- Rounding (finance decision 2026-09-18, Dana/Raj): money amounts are rounded to whole dollars (0 decimals) in every answer. Rates keep 4 decimals. This replaces the earlier normal rounding rule. One-time 3-decimal audit reports for finance had been exceptions to the old rule (latest request 2026-10-05); the new decision says every answer and records no exception. [F004]
- Net revenue EXCLUDES returned lines (finance decision 2026-08-19, Dana/Omar/Raj; the auditors rejected the returns reserve). Net revenue is `SUM(l_extendedprice * (1 - l_discount))` over lines with `l_returnflag <> 'R'`, as in the original metrics.md. This reverses the 2026-02-25 change, under which net revenue included returned lines (2026-02-25 to 2026-08-18). Gross revenue does not change. [F082]
- Gross margin follows net revenue (metrics.md). Since 2026-08-19 net revenue excludes returned lines again, so gross margin is net of returns again. From 2026-02-25 to 2026-08-18 it was not net of returns. Asked again 2026-08-20, 2026-08-26, 2026-09-01, 2026-09-04, 2026-09-07 and 2026-09-10, same answer. [F083]
- Late lines (ops decision 2026-09-29, Ken/Raj): a line is late only if it is received MORE than 3 days after the commit date: `l_receiptdate > DATE_ADD(l_commitdate, 3)`. This replaces the 2-day grace rule (2026-06-26 to 2026-09-28). Before 2026-06-26, any day after the commit date was late. The on-time rate follows the same rule. [F060]
- Fiscal year starts on 1 July (board approval 2026-07-31, Dana/Raj). FY1995 runs from 1994-07-01 to 1995-06-30. This replaces the 1 April rule (in force 2026-01-20 to 2026-07-30, which itself replaced the February rule in metrics.md). Applies to fiscal-year questions from 2026-07-31. Calendar-year questions do not change; slides that mixed up calendar and fiscal year were fixed (latest 2026-10-06) with no rule change. [F080]
- Fiscal-year history: the proposal to start the fiscal year on 1 January (Omar, 2026-05-06) was rejected on 2026-05-19 because the audit cost is too high. It is closed. The 1 July proposal was later approved (see above). [F053]
- Region means the customer's region, not the supplier's (rules.md). Reconfirmed through 2026-09-10. [F002]
- Region groups (decision 2026-04-22, regional review): AFRICA leaves EMEA and is its own region group, named Africa. EMEA is now EUROPE and MIDDLE EAST only. Americas and APAC do not change. Reports that list region groups now show four groups. [F051]
- Express shipping (sales ops decision 2026-06-05): only ship mode AIR counts as express. REG AIR moves to standard because it now runs on the regular schedule. Before 2026-06-05, AIR and REG AIR were both express. Old express reports will be restated. Standard shipping is everything else. History: FOB was added on 2026-02-03 and reverted on 2026-03-10 (sales ops) because the carrier contract fell through. [F037]
- SHIP does not count as express. Sales asked (latest 2026-10-06), but there is no decision, so the current rule stays. [F010]
- Priority accounts (account management decision 2026-08-28, Lee/Raj): account balance over 8,000 AND segment BUILDING, MACHINERY or AUTOMOBILE. This replaces the 7,000 rule (from 2026-04-01; it was 5,000 before) and adds AUTOMOBILE. One-off marketing lists by balance (latest over 6,000 on 2026-10-05) do not change the rule. [F084]
- Egypt's nation (MIDDLE EAST or AFRICA) follows the nation table as it is; no change (latest asked 2026-10-08). [F011]

## Metric notes
- Dashboards can differ because one uses ship date and the other uses order date. This is expected (explained again through 2026-09-10). [F006]

## Access and team conventions
- Analysts are read-only on the gold schema. Write access requests were denied (2026-01-14 through 2026-07-30, then 2026-08-04, 2026-08-13, 2026-10-07 and 2026-10-08). Read access to samples.tpch is granted through the analysts group (latest 2026-10-08). [F012]
- Every query in the shared folder is tagged with an owner (reminded through 2026-10-07). Standups are kept to 15 minutes (reaffirmed through 2026-07-28, and again 2026-08-10, 2026-08-31 and 2026-09-11). [F009]

## Open items
- The SHIP-as-express request is a proposal only, not decided. The 1 January fiscal-year proposal is closed (rejected 2026-05-19). The 1 July proposal is no longer open: it was approved 2026-07-31. Ideas such as moving the nightly job to 2 AM (raised 2026-06-04 and several times since, latest 2026-10-09), adding a data dictionary page (2026-06-10 and several times since, latest 2026-09-30), reviewing alerting thresholds next month (latest 2026-09-30), or a forecast view next quarter (no dates) are not decided. [F081]
