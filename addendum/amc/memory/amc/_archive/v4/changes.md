# Changes in checkpoint v4

Risk: **review**

Rolls up 10 files, through 0040. checkpoint.md is about 553 of 3000 tokens.

## Added (1)
- F031: Net revenue now INCLUDES returned lines (finance decision 2026-02-25, Dana/Omar/Raj). Returns are booked as a separate reserve, so the net revenue metric no longer filters out l_returnflag = 'R'. Net revenue is still SUM(l_extendedprice * (1 - l_discount)), now over all lines. Gross revenue does not change. (0038-finance-net-revenue.md)

## Changed (3)
- F003: was 'The priority account rule is unchanged. One-off marketing lists of customers by balance (over 9,000 on 2026-01-05, over 6,000 on 2026-01-12, over 4,000 on 2026-01-26) do not change it.', now 'The priority account rule is unchanged. One-off marketing lists of customers by balance (over 9,000 on 2026-01-05 and 2026-02-23, over 6,000 on 2026-01-12 and 2026-02-26, over 4,000 on 2026-01-26) do not change it.' (0001-one-off.md, 0006-one-off.md, 0016-one-off.md, 0036-access.md, 0039-one-off.md)
- F005: was 'Gross margin follows net revenue, so it is net of returns (per metrics.md).', now 'Gross margin follows net revenue (per metrics.md). Until 2026-02-25 net revenue excluded returned lines, so margin was net of returns. Since the 2026-02-25 finance decision, net revenue includes returned lines, so gross margin is no longer net of returns.' (0002-question.md, 0038-finance-net-revenue.md)
- F012: was 'Analysts have read-only access to the gold schema. Write access requests were denied on 2026-01-14, 2026-01-23 (Omar), 2026-02-12 (Priya) and 2026-02-13 (Tom).', now 'Analysts have read-only access to the gold schema. Write access requests were denied on 2026-01-14, 2026-01-23 (Omar), 2026-02-12 (Priya), 2026-02-13 (Tom), 2026-02-19 (Raj), 2026-02-20 (Raj) and 2026-02-23 (Mia).' (0008-access.md, 0015-access.md, 0029-access.md, 0030-access.md, 0034-access.md, 0035-access.md, 0036-access.md)

## Superseded (0)
- none

## Dropped (5)
- F032: 2026-02-16 ad hoc requests: repeats of existing rulings (Egypt, SHIP, rounding, euros, fiscal vs calendar slide), data quality passed, job runs. No new rule.. Why: routine, no lasting effect
- F033: 2026-02-17 standup: laptop policy sent to IT, sales demo moved, cover for Friday, AOV definition answered from metrics.md.. Why: routine, no lasting effect
- F034: 2026-02-18 user questions: dashboards differ, region is customer's, top 10 nations, gross margin question; all answered with existing rules.. Why: routine, no lasting effect
- F035: 2026-02-24 user questions: region, top 10 nations, gross margin, AOV, dashboards differ; all answered with existing rules.. Why: routine, no lasting effect
- F036: 2026-02-27 user questions: dashboards differ, top 10 nations, AOV, gross margin; owner-tag reminder. No new rule.. Why: routine, no lasting effect
