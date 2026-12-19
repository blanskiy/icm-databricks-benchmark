# Checkpoint

## Business rules in force
- Currency: we do not convert currency. Answer revenue in dollars, even if a partner asks for euros (asked again 2026-03-17 and 2026-03-25). [F001]
- Net revenue now INCLUDES returned lines (finance decision 2026-02-25). Returns are booked as a separate reserve, so net revenue no longer filters out `l_returnflag = 'R'`. Net revenue is still `SUM(l_extendedprice * (1 - l_discount))`, now over all lines. Gross revenue does not change. [F031]
- Gross margin follows net revenue (metrics.md). Because net revenue now includes returned lines (since 2026-02-25), gross margin is no longer net of returns; before that date it was. [F005]
- Fiscal year starts on 1 April, not 1 February (decided 2026-01-20, finance sync). FY1995 runs from 1994-04-01 to 1995-03-31. This replaces the February rule in metrics.md and applies to every fiscal-year question from 2026-01-20. Calendar-year questions do not change (a slide that mixed up calendar and fiscal year was fixed 2026-03-25, no rule change). [F016]
- Region means the customer's region, not the supplier's (rules.md). Reconfirmed through 2026-03-27. [F002]
- Express shipping: only ship modes AIR and REG AIR count as express. FOB was added on 2026-02-03 but that change was reverted on 2026-03-10 (sales ops) because the carrier contract fell through. Standard shipping is everything else. [F037]
- SHIP does not count as express. Sales asked (latest 2026-03-25), but there is no decision, so the current rule stays. [F010]
- Priority account rule is unchanged. One-off marketing lists by balance (over 9,000, over 6,500, over 6,000, over 4,000, repeated through 2026-03-25) do not change it. [F003]
- Rounding: the normal rounding rule is unchanged. One-time 3-decimal audit reports for finance are exceptions only. [F004]
- Egypt's region (MIDDLE EAST or AFRICA) follows the nation table as it is. [F011]

## Metric notes
- Dashboards can differ because one uses ship date and the other uses order date. This is expected. [F006]

## Access and team conventions
- Analysts are read-only on the gold schema. Write access requests were denied (2026-01-14, 2026-01-23, 2026-02-12, 2026-02-13, 2026-02-19, 2026-02-20, 2026-02-23, 2026-03-09, 2026-03-12, 2026-03-17). [F012]
- Every query in the shared folder is tagged with an owner. Standups are kept to 15 minutes. [F009]

## Open items
- No pending decisions. The SHIP-as-express request is a proposal only. Ideas such as moving the nightly job to 2 AM or adding a data dictionary page are not decided.
