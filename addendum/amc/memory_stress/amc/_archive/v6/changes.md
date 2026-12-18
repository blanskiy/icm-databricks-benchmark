# Changes in checkpoint v6

Risk: **review**

Rolls up 10 files, through 0060. checkpoint.md is about 546 of 2000 tokens.

## Added (1)
- F062: Net revenue now INCLUDES returned lines (decided by finance, controller Omar). It is still SUM(l_extendedprice * (1 - l_discount)), now computed over all lines. This replaces the earlier net-of-returns definition. (0060-finance-net-incl-returns.md)

## Changed (2)
- F003: was 'Gross margin follows net revenue (net of returns, per metrics.md). AOV is defined in metrics.md.', now 'Gross margin follows net revenue. Net revenue now includes returned lines (no longer net of returns; see F062). AOV is defined in metrics.md.' (0001-question.md, 0060-finance-net-incl-returns.md)
- F014: was 'Marketing lists of customers with a balance over 6,000 and over 9,000 were one-offs and do NOT change the priority account rule.', now 'Marketing lists of customers with a balance over 4,000, 6,000 and 9,000 were one-offs and do NOT change the priority account rule.' (0008-one-off.md, 0036-one-off.md, 0049-one-off.md, 0057-one-off.md)

## Superseded (0)
- none

## Dropped (8)
- F054: Routine questions, one-time 3-decimal audit report request (rounding rule unchanged) and job run table; no new rule.. Why: routine, no lasting effect
- F055: Planning chatter (alerting review, possible 2 AM nightly job, forecast view idea), region question answered; no decision.. Why: routine, no lasting effect
- F056: Standup notes; Sofia granted samples.tpch read access through the analysts group (already covered by existing access rule).. Why: routine, no lasting effect
- F057: Ad hoc requests repeating SHIP-as-express (no decision), Egypt region (nation table), calendar vs fiscal year slide fix, no currency conversion, AOV question; no rule change.. Why: routine, no lasting effect
- F058: Planning notes and Tom granted samples.tpch read access through the analysts group; no rule change.. Why: routine, no lasting effect
- F059: Planning notes and job runs; no rule change.. Why: routine, no lasting effect
- F060: User questions (AOV, dashboards ship vs order date, customer region) answered per existing rules; service principal rotated.. Why: routine, no lasting effect
- F061: User questions (region, top 10 nations, AOV, gross margin, dashboards, Egypt) answered per existing rules; no change.. Why: routine, no lasting effect
