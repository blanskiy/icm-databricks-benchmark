# Changes in checkpoint v13

Risk: **review**

Rolls up 10 files, through 0130. checkpoint.md is about 856 of 2000 tokens.

## Added (1)
- F109: A VIP customer is a customer in segment HOUSEHOLD with an account balance over 9,000 (new definition from accounts, 2026-07-03; stated as stable, no change planned). This is separate from the priority account rule. (0130-accounts-vip.md)

## Changed (6)
- F001: was 'Region in analyses is the customer's region, not the supplier's (per rules.md). Reconfirmed 2026-05-25.', now 'Region in analyses is the customer's region, not the supplier's (per rules.md). Reconfirmed, latest 2026-06-23.' (0001-question.md, 0075-question.md, 0101-question.md, 0121-question.md, 0122-question.md)
- F002: was 'Top-N nation lists (e.g. top 10 nations) are ordered by the metric, with ties broken by key. Reconfirmed, latest 2026-06-12.', now 'Top-N nation lists (e.g. top 10 nations) are ordered by the metric, with ties broken by key. Reconfirmed, latest 2026-06-30.' (0001-question.md, 0075-question.md, 0101-question.md, 0112-question.md, 0115-access.md, 0121-question.md, 0122-question.md, 0127-question.md)
- F003: was 'Gross margin follows net revenue. Net revenue now includes returned lines (no longer net of returns; see F062). AOV is defined in metrics.md. Reconfirmed 2026-06-15.', now 'Gross margin follows net revenue. Net revenue now includes returned lines (no longer net of returns; see F062). AOV is defined in metrics.md. Reconfirmed, latest 2026-06-30.' (0001-question.md, 0060-finance-net-incl-returns.md, 0112-question.md, 0116-planning.md, 0121-question.md, 0122-question.md, 0127-question.md)
- F004: was 'Dashboards can differ because one uses ship date and the other order date. State which date basis is used. Reconfirmed, latest 2026-06-18.', now 'Dashboards can differ because one uses ship date and the other order date. State which date basis is used. Reconfirmed, latest 2026-06-30.' (0001-question.md, 0075-question.md, 0101-question.md, 0112-question.md, 0119-run-log.md, 0127-question.md)
- F005: was 'Analysts have read-only access to the gold schema. Write access requests are denied (latest 2026-06-03). Read access to samples.tpch is granted through the analysts group (latest 2026-06-17).', now 'Analysts have read-only access to the gold schema. Write access requests are denied (latest 2026-07-02). Read access to samples.tpch is granted through the analysts group (latest 2026-07-02).' (0002-access.md, 0074-access.md, 0079-access.md, 0102-access.md, 0108-standup.md, 0115-access.md, 0118-one-off.md, 0121-question.md, 0128-access.md, 0129-access.md)
- F011: was 'No currency conversion: revenue is answered in dollars, even if a partner asks for euros. Reconfirmed, latest on 2026-06-17.', now 'No currency conversion: revenue is answered in dollars, even if a partner asks for euros. Reconfirmed, latest on 2026-06-23.' (0008-one-off.md, 0009-one-off.md, 0065-one-off.md, 0073-one-off.md, 0076-one-off.md, 0077-one-off.md, 0107-one-off.md, 0109-one-off.md, 0118-one-off.md, 0122-question.md)

## Superseded (0)
- none

## Dropped (4)
- F105: Standup 2026-06-24: laptop policy sent to IT, demo moved, SQL style guide pairing, query owner tags reminder. Job run table only.. Why: routine, no lasting effect
- F106: Run log 2026-06-25: warehouse auto-stop, job cost within limit, row counts and data quality checks passed, forecast view idea with no dates.. Why: routine, no lasting effect
- F107: Standup 2026-06-26: standup length, query owner tags reminder, SQL style guide pairing, row counts match source.. Why: routine, no lasting effect
- F108: Run log 2026-06-29: orders extract retry succeeded after a network blip, warehouse auto-stop, data quality passed, data dictionary page idea.. Why: routine, no lasting effect
