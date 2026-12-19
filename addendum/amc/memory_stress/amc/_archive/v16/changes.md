# Changes in checkpoint v16

Risk: **review**

Rolls up 10 files, through 0160. checkpoint.md is about 927 of 2000 tokens.

## Added (0)
- none

## Changed (5)
- F001: was 'Region in analyses is the customer's region, not the supplier's (per rules.md). Reconfirmed, latest 2026-07-13.', now 'Region in analyses is the customer's region, not the supplier's (per rules.md). Reconfirmed, latest 2026-08-06.' (0001-question.md, 0075-question.md, 0101-question.md, 0121-question.md, 0122-question.md, 0134-question.md, 0136-question.md, 0154-planning.md)
- F005: was 'Analysts have read-only access to the gold schema. Write access requests are denied (latest 2026-07-28). Read access to samples.tpch is granted through the analysts group (latest 2026-07-28).', now 'Analysts have read-only access to the gold schema. Write access requests are denied (latest 2026-08-13). Read access to samples.tpch is granted through the analysts group (latest 2026-08-13).' (0002-access.md, 0074-access.md, 0079-access.md, 0102-access.md, 0108-standup.md, 0115-access.md, 0118-one-off.md, 0121-question.md, 0128-access.md, 0129-access.md, 0139-access.md, 0147-access.md, 0159-access.md)
- F011: was 'No currency conversion: revenue is answered in dollars, even if a partner asks for euros. Reconfirmed, latest on 2026-07-14.', now 'No currency conversion: revenue is answered in dollars, even if a partner asks for euros. Reconfirmed, latest on 2026-08-10.' (0008-one-off.md, 0009-one-off.md, 0065-one-off.md, 0073-one-off.md, 0076-one-off.md, 0077-one-off.md, 0107-one-off.md, 0109-one-off.md, 0118-one-off.md, 0122-question.md, 0131-one-off.md, 0137-one-off.md, 0151-standup.md, 0156-one-off.md)
- F013: was 'Sales asked if SHIP could count as express. This is only a proposal; no decision was made, asked again latest on 2026-07-15 with no decision. SHIP does not count as express. Express is AIR and REG AIR (see F071).', now 'Sales asked if SHIP could count as express. This is only a proposal; no decision was made, asked again latest on 2026-08-10 with no decision. SHIP does not count as express. Express is AIR and REG AIR (see F071).' (0008-one-off.md, 0049-one-off.md, 0065-one-off.md, 0070-sales-express-fob-revert.md, 0073-one-off.md, 0076-one-off.md, 0077-one-off.md, 0109-one-off.md, 0118-one-off.md, 0131-one-off.md, 0133-run-log.md, 0137-one-off.md, 0138-one-off.md, 0156-one-off.md)
- F015: was 'The normal rounding rule is unchanged. A 3-decimal report for a finance audit sample was a one-time exception (requested again, latest 2026-07-15, still no rule change).', now 'The normal rounding rule is unchanged. A 3-decimal report for a finance audit sample was a one-time exception (requested again, latest 2026-08-11, still no rule change).' (0009-one-off.md, 0077-one-off.md, 0101-question.md, 0107-one-off.md, 0118-one-off.md, 0131-one-off.md, 0136-question.md, 0137-one-off.md, 0138-one-off.md, 0153-standup.md, 0156-one-off.md, 0157-standup.md)

## Superseded (0)
- none

## Dropped (4)
- F119: Planning note 2026-08-04: backlog grooming, data dictionary idea, forecast view wish; no rule or decision.. Why: routine, no lasting effect
- F120: Planning note 2026-08-07: backlog grooming, possible 2 AM nightly job move (to be discussed), test query timeout; no rule or decision.. Why: routine, no lasting effect
- F121: Run log 2026-08-12: data quality checks passed, orders extract retry succeeded after a network blip.. Why: routine, no lasting effect
- F122: Run log 2026-08-14: job cost within limit, test query timeout, warehouse auto-stop, audit log review with no unusual access.. Why: routine, no lasting effect
