# Checkpoint

## Business rules in force
- Currency: we do not convert currency. Answer revenue in dollars, even if a partner asks for euros (asked again 2026-03-17, 2026-03-25, 2026-04-24, 2026-05-01, 2026-05-11, 2026-05-15, 2026-05-25, 2026-05-28, 2026-06-08, 2026-06-29 and 2026-06-30). [F001]
- Net revenue now INCLUDES returned lines (finance decision 2026-02-25). Returns are booked as a separate reserve, so net revenue no longer filters out `l_returnflag = 'R'`. Net revenue is still `SUM(l_extendedprice * (1 - l_discount))`, now over all lines. Gross revenue does not change. [F031]
- Gross margin follows net revenue (metrics.md). Because net revenue now includes returned lines (since 2026-02-25), gross margin is no longer net of returns; before that date it was. Asked again through 2026-07-13, same answer. [F005]
- Late lines (ops decision 2026-06-26, Ken/Raj): a line is late only if it is received MORE than 2 days after the commit date: `l_receiptdate > DATE_ADD(l_commitdate, 2)`. Before 2026-06-26, any day after the commit date was late. The on-time rate follows the same rule. [F060]
- Fiscal year starts on 1 April, not 1 February (decided 2026-01-20, finance sync). FY1995 runs from 1994-04-01 to 1995-03-31. This replaces the February rule in metrics.md and applies to every fiscal-year question from 2026-01-20. Calendar-year questions do not change (slides that mixed up calendar and fiscal year were fixed 2026-03-25, 2026-04-09, 2026-04-10, 2026-04-16, 2026-04-24, 2026-04-27, 2026-05-25, 2026-05-28, 2026-06-01, 2026-06-19 and 2026-06-30, no rule change). [F016]
- The proposal to move the fiscal year start to 1 January (Omar, 2026-05-06) was rejected on 2026-05-19 because the audit cost is too high. The fiscal year still starts on 1 April. [F053]
- Region means the customer's region, not the supplier's (rules.md). Reconfirmed through 2026-07-14. [F002]
- Region groups (decision 2026-04-22, regional review): AFRICA leaves EMEA and is its own region group, named Africa. EMEA is now EUROPE and MIDDLE EAST only. Americas and APAC do not change. Reports that list region groups now show four groups. [F051]
- Express shipping (sales ops decision 2026-06-05): only ship mode AIR counts as express. REG AIR moves to standard because it now runs on the regular schedule. Before 2026-06-05, AIR and REG AIR were both express. Old express reports will be restated. Standard shipping is everything else. History: FOB was added on 2026-02-03 and reverted on 2026-03-10 (sales ops) because the carrier contract fell through. [F037]
- SHIP does not count as express. Sales asked (latest 2026-07-09), but there is no decision, so the current rule stays. [F010]
- Priority accounts: account balance over 7,000 (account management decision 2026-04-01; it was 5,000 before). Segments stay BUILDING and MACHINERY. One-off marketing lists by balance (over 9,000, over 6,500, over 6,000, over 4,000, repeated through 2026-07-02) do not change the rule. [F003]
- Rounding: the normal rounding rule is unchanged. One-time 3-decimal audit reports for finance are exceptions only (latest 2026-07-13). [F004]
- Egypt's nation (MIDDLE EAST or AFRICA) follows the nation table as it is; no change (latest asked 2026-06-29). [F011]

## Metric notes
- Dashboards can differ because one uses ship date and the other uses order date. This is expected (explained again through 2026-07-14). [F006]

## Access and team conventions
- Analysts are read-only on the gold schema. Write access requests were denied (2026-01-14 through 2026-06-12, then 2026-06-25, 2026-07-01, 2026-07-03, 2026-07-06 and 2026-07-16). [F012]
- Every query in the shared folder is tagged with an owner (reminded 2026-05-11, 2026-06-12, 2026-06-17, 2026-06-22, 2026-06-30, 2026-07-02 and 2026-07-09). Standups are kept to 15 minutes (reaffirmed 2026-05-14, 2026-06-12, 2026-06-22, 2026-07-02 and 2026-07-09). [F009]

## Open items
- Pending proposal, not a decision: Dana/Omar (2026-07-17) propose starting the fiscal year on 1 July after the merger. It waits for board approval. Do not change reports; the fiscal year still starts on 1 April. [F070]
- The 1 January fiscal-year proposal is closed (rejected 2026-05-19). The SHIP-as-express request is a proposal only. Ideas such as moving the nightly job to 2 AM (raised 2026-06-04, again 2026-06-10, 2026-06-17 and 2026-06-24), adding a data dictionary page (2026-06-10, 2026-06-16, 2026-06-24), reviewing alerting thresholds next month, or a forecast view next quarter are not decided.
