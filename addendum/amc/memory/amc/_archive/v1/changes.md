# Changes in checkpoint v1

Risk: **review**

Rolls up 10 files, through 0010. checkpoint.md is about 284 of 3000 tokens.

## Added (10)
- F001: Currency: we do not convert currency. Answer revenue in dollars, even when a partner asks for euros. (0001-one-off.md, 0006-one-off.md, 0007-one-off.md, 0009-run-log.md)
- F002: Region is the customer's region, not the supplier's (per rules.md). (0001-one-off.md, 0002-question.md)
- F003: The priority account rule is unchanged. One-off marketing lists of customers by balance (over 9,000 on 2026-01-05, over 6,000 on 2026-01-12) do not change it. (0001-one-off.md, 0006-one-off.md)
- F004: The normal rounding rule is unchanged. One-time finance audit-sample reports with 3 decimals are exceptions and do not change it. (0001-one-off.md, 0006-one-off.md, 0007-one-off.md)
- F005: Gross margin follows net revenue, so it is net of returns (per metrics.md). (0002-question.md)
- F006: Two dashboards can differ because one uses ship date and the other uses order date. This was explained to users and is not a defect. (0002-question.md)
- F009: Team conventions: every query in the shared folder is tagged with an owner. Standups are kept to 15 minutes. (0005-standup.md, 0003-run-log.md)
- F010: SHIP does not count as express. Sales asked, but no decision was made and the current rule stays. (0006-one-off.md, 0007-one-off.md)
- F011: Whether Egypt belongs to MIDDLE EAST or AFRICA follows the nation table as it is. No change. (0006-one-off.md, 0007-one-off.md)
- F012: Analysts have read-only access to the gold schema. A write access request was denied on 2026-01-14. (0008-access.md)

## Changed (0)
- none

## Superseded (0)
- none

## Dropped (4)
- F007: Run log 2026-01-07: DQ checks passed, nightly revenue job OK, standup length reminder.. Why: routine, no lasting effect
- F008: Run log 2026-01-08: DQ passed, test query timeout, row counts match, read access to samples.tpch granted to Ken via analysts group.. Why: routine, no lasting effect
- F013: Run log 2026-01-15: test query timeout, warehouse auto-stop after 14 minutes idle as configured, nightly revenue job OK.. Why: routine, no lasting effect
- F014: Run log 2026-01-16: orders extract retry succeeded after a network blip, row counts match source.. Why: routine, no lasting effect
