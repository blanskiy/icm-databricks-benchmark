# Changes in checkpoint v12

Risk: **review**

Rolls up 10 files, through 0120. checkpoint.md is about 806 of 2000 tokens.

## Added (1)
- F104: AFRICA leaves EMEA and becomes its own region group named Africa. EMEA is now EUROPE and MIDDLE EAST only. Decided 2026-06-19 (regional). (0120-regional-emea-africa.md)

## Changed (9)
- F002: was 'Top-N nation lists (e.g. top 10 nations) are ordered by the metric, with ties broken by key. Reconfirmed 2026-05-25.', now 'Top-N nation lists (e.g. top 10 nations) are ordered by the metric, with ties broken by key. Reconfirmed, latest 2026-06-12.' (0001-question.md, 0075-question.md, 0101-question.md, 0112-question.md, 0115-access.md)
- F003: was 'Gross margin follows net revenue. Net revenue now includes returned lines (no longer net of returns; see F062). AOV is defined in metrics.md.', now 'Gross margin follows net revenue. Net revenue now includes returned lines (no longer net of returns; see F062). AOV is defined in metrics.md. Reconfirmed 2026-06-15.' (0001-question.md, 0060-finance-net-incl-returns.md, 0112-question.md, 0116-planning.md)
- F004: was 'Dashboards can differ because one uses ship date and the other order date. State which date basis is used. Reconfirmed 2026-05-25.', now 'Dashboards can differ because one uses ship date and the other order date. State which date basis is used. Reconfirmed, latest 2026-06-18.' (0001-question.md, 0075-question.md, 0101-question.md, 0112-question.md, 0119-run-log.md)
- F005: was 'Analysts have read-only access to the gold schema. Write access requests are denied (latest 2026-06-03). Read access to samples.tpch is granted through the analysts group (latest 2026-05-26).', now 'Analysts have read-only access to the gold schema. Write access requests are denied (latest 2026-06-03). Read access to samples.tpch is granted through the analysts group (latest 2026-06-17).' (0002-access.md, 0074-access.md, 0079-access.md, 0102-access.md, 0108-standup.md, 0115-access.md, 0118-one-off.md)
- F011: was 'No currency conversion: revenue is answered in dollars, even if a partner asks for euros. Reconfirmed, latest on 2026-06-04.', now 'No currency conversion: revenue is answered in dollars, even if a partner asks for euros. Reconfirmed, latest on 2026-06-17.' (0008-one-off.md, 0009-one-off.md, 0065-one-off.md, 0073-one-off.md, 0076-one-off.md, 0077-one-off.md, 0107-one-off.md, 0109-one-off.md, 0118-one-off.md)
- F012: was 'Egypt's region follows the nation table as it is (no override between MIDDLE EAST and AFRICA). Reconfirmed when the regional team asked again, latest on 2026-06-04.', now 'Egypt's region follows the nation table as it is (no override between MIDDLE EAST and AFRICA). Reconfirmed when the regional team asked again, latest on 2026-06-17.' (0008-one-off.md, 0009-one-off.md, 0043-planning.md, 0065-one-off.md, 0107-one-off.md, 0109-one-off.md, 0118-one-off.md)
- F013: was 'Sales asked if SHIP could count as express. This is only a proposal; no decision was made, asked again latest on 2026-06-04 with no decision. SHIP does not count as express. Express is AIR and REG AIR (see F071).', now 'Sales asked if SHIP could count as express. This is only a proposal; no decision was made, asked again latest on 2026-06-17 with no decision. SHIP does not count as express. Express is AIR and REG AIR (see F071).' (0008-one-off.md, 0049-one-off.md, 0065-one-off.md, 0070-sales-express-fob-revert.md, 0073-one-off.md, 0076-one-off.md, 0077-one-off.md, 0109-one-off.md, 0118-one-off.md)
- F014: was 'Marketing lists of customers with a balance over 4,000, 6,000 and 9,000 were one-offs (latest 2026-06-04) and do NOT change the priority account rule.', now 'Marketing lists of customers with a balance over 4,000, 6,000 and 9,000 were one-offs (latest 2026-06-17; a 6,000 list again on 2026-06-08) and do NOT change the priority account rule.' (0008-one-off.md, 0036-one-off.md, 0049-one-off.md, 0057-one-off.md, 0065-one-off.md, 0073-one-off.md, 0076-one-off.md, 0077-one-off.md, 0107-one-off.md, 0109-one-off.md, 0111-planning.md, 0118-one-off.md)
- F015: was 'The normal rounding rule is unchanged. A 3-decimal report for a finance audit sample was a one-time exception (again requested 2026-06-02, still no rule change).', now 'The normal rounding rule is unchanged. A 3-decimal report for a finance audit sample was a one-time exception (again requested 2026-06-17, still no rule change).' (0009-one-off.md, 0077-one-off.md, 0101-question.md, 0107-one-off.md, 0118-one-off.md)

## Superseded (0)
- none

## Dropped (3)
- F101: Run log 2026-06-10: orders extract retry after network blip, row counts match, cost within limit.. Why: routine, no lasting effect
- F102: Standup 2026-06-11: laptop policy question, coverage, service principal rotation.. Why: routine, no lasting effect
- F103: Planning 2026-06-16: forecast view idea (no dates), backlog grooming, alerting review next month.. Why: routine, no lasting effect
