# Checkpoint

## Business rules in force
- Currency: we do not convert currency. Answer revenue in dollars, even if a partner asks for euros. [F001]
- Region means the customer's region, not the supplier's (rules.md). [F002]
- Priority account rule is unchanged. One-off marketing lists by balance do not change it. [F003]
- Rounding: the normal rounding rule is unchanged. One-time 3-decimal audit reports for finance are exceptions only. [F004]
- Gross margin follows net revenue, so it is net of returns (metrics.md). [F005]
- SHIP does not count as express. Sales asked, but there is no decision, so the current rule stays. [F010]
- Egypt's region (MIDDLE EAST or AFRICA) follows the nation table as it is. [F011]

## Metric notes
- Dashboards can differ because one uses ship date and the other uses order date. This is expected. [F006]

## Access and team conventions
- Analysts are read-only on the gold schema. Write access was denied. [F012]
- Every query in the shared folder is tagged with an owner. Standups are kept to 15 minutes. [F009]

## Open items
- No pending decisions. The SHIP-as-express request is a proposal only.
