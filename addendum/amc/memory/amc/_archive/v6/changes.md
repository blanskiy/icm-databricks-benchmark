# Changes in checkpoint v6

Risk: **review**

Rolls up 10 files, through 0060. checkpoint.md is about 636 of 3000 tokens.

## Added (0)
- none

## Changed (10)
- F001: was 'Currency: we do not convert currency. Answer revenue in dollars, even when a partner asks for euros.', now 'Currency: we do not convert currency. Answer revenue in dollars, even when a partner asks for euros (asked again 2026-03-17 and 2026-03-25).' (0001-one-off.md, 0006-one-off.md, 0007-one-off.md, 0009-run-log.md, 0052-access.md, 0058-one-off.md)
- F002: was 'Region is the customer's region, not the supplier's (per rules.md).', now 'Region is the customer's region, not the supplier's (per rules.md). Reconfirmed in user questions on 2026-03-20, 2026-03-24 and 2026-03-27.' (0001-one-off.md, 0002-question.md, 0055-run-log.md, 0057-question.md, 0060-run-log.md)
- F003: was 'The priority account rule is unchanged. One-off marketing lists of customers by balance (over 9,000 on 2026-01-05 and 2026-02-23, over 6,000 on 2026-01-12 and 2026-02-26, over 4,000 on 2026-01-26) do not change it.', now 'The priority account rule is unchanged. One-off marketing lists of customers by balance (over 9,000 on 2026-01-05 and 2026-02-23, over 6,500 on 2026-03-25, over 6,000 on 2026-01-12 and 2026-02-26, over 4,000 on 2026-01-26) do not change it.' (0001-one-off.md, 0006-one-off.md, 0016-one-off.md, 0036-access.md, 0039-one-off.md, 0058-one-off.md)
- F005: was 'Gross margin follows net revenue (per metrics.md). Until 2026-02-25 net revenue excluded returned lines, so margin was net of returns. Since the 2026-02-25 finance decision, net revenue includes returned lines, so gross margin is no longer net of returns.', now 'Gross margin follows net revenue (per metrics.md). Until 2026-02-25 net revenue excluded returned lines, so margin was net of returns. Since the 2026-02-25 finance decision, net revenue includes returned lines, so gross margin is no longer net of returns. Asked again 2026-03-24; answer is to follow net revenue per metrics.md.' (0002-question.md, 0038-finance-net-revenue.md, 0057-question.md)
- F006: was 'Two dashboards can differ because one uses ship date and the other uses order date. This was explained to users and is not a defect.', now 'Two dashboards can differ because one uses ship date and the other uses order date. This was explained to users (again on 2026-03-24) and is not a defect.' (0002-question.md, 0057-question.md)
- F009: was 'Team conventions: every query in the shared folder is tagged with an owner. Standups are kept to 15 minutes.', now 'Team conventions: every query in the shared folder is tagged with an owner (reminder 2026-03-18). Standups are kept to 15 minutes.' (0003-run-log.md, 0005-standup.md, 0053-planning.md)
- F010: was 'SHIP does not count as express. Sales asked, but no decision was made and the current rule stays.', now 'SHIP does not count as express. Sales asked (again on 2026-03-25), but no decision was made and the current rule stays.' (0006-one-off.md, 0007-one-off.md, 0058-one-off.md)
- F011: was 'Whether Egypt belongs to MIDDLE EAST or AFRICA follows the nation table as it is. No change.', now 'Whether Egypt belongs to MIDDLE EAST or AFRICA follows the nation table as it is. No change (reconfirmed 2026-03-25).' (0006-one-off.md, 0007-one-off.md, 0058-one-off.md)
- F012: was 'Analysts have read-only access to the gold schema. Write access requests were denied on 2026-01-14, 2026-01-23 (Omar), 2026-02-12 (Priya), 2026-02-13 (Tom), 2026-02-19 (Raj), 2026-02-20 (Raj), 2026-02-23 (Mia), 2026-03-09 (Ana) and 2026-03-12 (Tom).', now 'Analysts have read-only access to the gold schema. Write access requests were denied on 2026-01-14, 2026-01-23 (Omar), 2026-02-12 (Priya), 2026-02-13 (Tom), 2026-02-19 (Raj), 2026-02-20 (Raj), 2026-02-23 (Mia), 2026-03-09 (Ana), 2026-03-12 (Tom) and 2026-03-17 (Mia).' (0008-access.md, 0015-access.md, 0029-access.md, 0030-access.md, 0034-access.md, 0035-access.md, 0036-access.md, 0046-access.md, 0049-access.md, 0052-access.md)
- F016: was 'Fiscal year starts on 1 April, not 1 February (decided in finance sync 2026-01-20). FY1995 runs from 1994-04-01 to 1995-03-31. This replaces the February rule in metrics.md and applies to every fiscal-year question from 2026-01-20. Calendar-year questions do not change.', now 'Fiscal year starts on 1 April, not 1 February (decided in finance sync 2026-01-20). FY1995 runs from 1994-04-01 to 1995-03-31. This replaces the February rule in metrics.md and applies to every fiscal-year question from 2026-01-20. Calendar-year questions do not change. A slide that used calendar year where fiscal year was meant was fixed on 2026-03-25; no rule change.' (0012-finance-sync-fiscal-year.md, 0058-one-off.md)

## Superseded (0)
- none

## Dropped (4)
- F045: Planning 2026-03-16: possible move of the nightly job to 2 AM (to be discussed), forecast view wanted next quarter, alerting thresholds to be reviewed next month, data dictionary page idea. Test query timeout and job runs. Nothing decided.. Why: routine, no lasting effect
- F046: Planning 2026-03-19: nightly job move to 2 AM still under discussion, forecast view idea, data dictionary draft, nightly revenue job ran without errors, job runs.. Why: routine, no lasting effect
- F047: Planning 2026-03-23: data dictionary page idea, alerting threshold review next month, backlog grooming, orders extract retry after network blip, job runs.. Why: routine, no lasting effect
- F048: Run log 2026-03-26: data quality check passed, test query timeout, job cost within limit, orders extract retry after network blip, row counts match, read access to samples.tpch granted to Dana via analysts group.. Why: routine, no lasting effect
