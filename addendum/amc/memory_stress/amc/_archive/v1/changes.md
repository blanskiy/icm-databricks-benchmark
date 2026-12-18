# Changes in checkpoint v1

Risk: **review**

Rolls up 10 files, through 0010. checkpoint.md is about 281 of 2000 tokens.

## Added (10)
- F001: Region in analyses is the customer's region, not the supplier's (per rules.md). (0001-question.md)
- F002: Top-N nation lists (e.g. top 10 nations) are ordered by the metric, with ties broken by key. (0001-question.md)
- F003: Gross margin follows net revenue (net of returns, per metrics.md). AOV is defined in metrics.md. (0001-question.md)
- F004: Dashboards can differ because one uses ship date and the other order date. State which date basis is used. (0001-question.md)
- F005: Analysts have read-only access to the gold schema. Write access requests are denied. Read access to samples.tpch is granted through the analysts group. (0002-access.md)
- F011: No currency conversion: revenue is answered in dollars, even if a partner asks for euros. (0008-one-off.md, 0009-one-off.md)
- F012: Egypt's region follows the nation table as it is (no override between MIDDLE EAST and AFRICA). (0008-one-off.md, 0009-one-off.md)
- F013: Sales asked if SHIP could count as express. This is only a proposal; no decision was made. The current express rule stays. (0008-one-off.md)
- F014: The marketing list of customers with balance over 6,000 was a one-off and does NOT change the priority account rule. (0008-one-off.md)
- F015: The normal rounding rule is unchanged. A 3-decimal report for a finance audit sample was a one-time exception. (0009-one-off.md)

## Changed (0)
- none

## Superseded (0)
- none

## Dropped (6)
- F006: Routine Q&A repeat, access-free, no new rule (2026-01-07).. Why: routine, no lasting effect
- F007: Routine access requests and job runs (2026-01-08).. Why: routine, no lasting effect
- F008: Routine Q&A and a slide fix (calendar vs fiscal year), no rule change (2026-01-09).. Why: routine, no lasting effect
- F009: Routine Q&A and job cost within daily limit (2026-01-12).. Why: routine, no lasting effect
- F010: Planning ideas (data dictionary page, forecast view next quarter, alerting threshold review next month), no decisions or dates.. Why: routine, no lasting effect
- F016: Routine run log: nightly jobs OK, test query timeout, warehouse auto-stop, audit review (2026-01-16).. Why: routine, no lasting effect
