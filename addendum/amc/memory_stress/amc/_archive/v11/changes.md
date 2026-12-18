# Changes in checkpoint v11

Risk: **review**

Rolls up 10 files, through 0110. checkpoint.md is about 747 of 2000 tokens.

## Added (1)
- F100: Premium brands are Brand#11 and Brand#22 (defined by product, 2026-06-05). (0110-product-premium-brands.md)

## Changed (9)
- F001: was 'Region in analyses is the customer's region, not the supplier's (per rules.md). Reconfirmed 2026-04-17.', now 'Region in analyses is the customer's region, not the supplier's (per rules.md). Reconfirmed 2026-05-25.' (0001-question.md, 0075-question.md, 0101-question.md)
- F002: was 'Top-N nation lists (e.g. top 10 nations) are ordered by the metric, with ties broken by key. Reconfirmed 2026-04-17.', now 'Top-N nation lists (e.g. top 10 nations) are ordered by the metric, with ties broken by key. Reconfirmed 2026-05-25.' (0001-question.md, 0075-question.md, 0101-question.md)
- F004: was 'Dashboards can differ because one uses ship date and the other order date. State which date basis is used. Reconfirmed 2026-04-17.', now 'Dashboards can differ because one uses ship date and the other order date. State which date basis is used. Reconfirmed 2026-05-25.' (0001-question.md, 0075-question.md, 0101-question.md)
- F005: was 'Analysts have read-only access to the gold schema. Write access requests are denied (latest 2026-04-23). Read access to samples.tpch is granted through the analysts group.', now 'Analysts have read-only access to the gold schema. Write access requests are denied (latest 2026-06-03). Read access to samples.tpch is granted through the analysts group (latest 2026-05-26).' (0002-access.md, 0074-access.md, 0079-access.md, 0102-access.md, 0108-standup.md)
- F011: was 'No currency conversion: revenue is answered in dollars, even if a partner asks for euros. Reconfirmed, latest on 2026-04-21.', now 'No currency conversion: revenue is answered in dollars, even if a partner asks for euros. Reconfirmed, latest on 2026-06-04.' (0008-one-off.md, 0009-one-off.md, 0065-one-off.md, 0073-one-off.md, 0076-one-off.md, 0077-one-off.md, 0107-one-off.md, 0109-one-off.md)
- F012: was 'Egypt's region follows the nation table as it is (no override between MIDDLE EAST and AFRICA). Reconfirmed when the regional team asked again, latest on 2026-04-03.', now 'Egypt's region follows the nation table as it is (no override between MIDDLE EAST and AFRICA). Reconfirmed when the regional team asked again, latest on 2026-06-04.' (0008-one-off.md, 0009-one-off.md, 0043-planning.md, 0065-one-off.md, 0107-one-off.md, 0109-one-off.md)
- F013: was 'Sales asked if SHIP could count as express. This is only a proposal; no decision was made, asked again latest on 2026-04-21 with no decision. SHIP does not count as express. Express is AIR and REG AIR (see F071).', now 'Sales asked if SHIP could count as express. This is only a proposal; no decision was made, asked again latest on 2026-06-04 with no decision. SHIP does not count as express. Express is AIR and REG AIR (see F071).' (0008-one-off.md, 0049-one-off.md, 0065-one-off.md, 0070-sales-express-fob-revert.md, 0073-one-off.md, 0076-one-off.md, 0077-one-off.md, 0109-one-off.md)
- F014: was 'Marketing lists of customers with a balance over 4,000, 6,000 and 9,000 were one-offs (latest 2026-04-21) and do NOT change the priority account rule.', now 'Marketing lists of customers with a balance over 4,000, 6,000 and 9,000 were one-offs (latest 2026-06-04) and do NOT change the priority account rule.' (0008-one-off.md, 0036-one-off.md, 0049-one-off.md, 0057-one-off.md, 0065-one-off.md, 0073-one-off.md, 0076-one-off.md, 0077-one-off.md, 0107-one-off.md, 0109-one-off.md)
- F015: was 'The normal rounding rule is unchanged. A 3-decimal report for a finance audit sample was a one-time exception (again requested 2026-04-21, still no rule change).', now 'The normal rounding rule is unchanged. A 3-decimal report for a finance audit sample was a one-time exception (again requested 2026-06-02, still no rule change).' (0009-one-off.md, 0077-one-off.md, 0101-question.md, 0107-one-off.md)

## Superseded (0)
- none

## Dropped (4)
- F096: Planning note 2026-05-27: only ideas and undecided items (nightly job at 2 AM, data dictionary page, forecast view); no decisions.. Why: routine, no lasting effect
- F097: Run log 2026-05-28: nightly job ok, row counts match; no lasting effect.. Why: routine, no lasting effect
- F098: Run log 2026-05-29: nightly job ok, retry succeeded after network blip; no lasting effect.. Why: routine, no lasting effect
- F099: Planning note 2026-06-01: only undecided ideas (nightly job at 2 AM, alerting review, data dictionary page); no decisions.. Why: routine, no lasting effect
