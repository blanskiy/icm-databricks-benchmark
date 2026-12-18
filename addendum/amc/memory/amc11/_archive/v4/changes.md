# Changes in checkpoint v4

Risk: **low**

Rolls up 10 notes, through 0040. 10 ops. Topics touched: net_revenue. checkpoint.md is about 574 of 3000 tokens.

## New topics (0)
- none

## Added (1)
- F0008 net_revenue/definition: Net revenue INCLUDES returned lines (decided 2026-02-25; returns are booked as a separate reserve). Do not filter on l_returnflag. SQL: SUM(l_extendedprice * (1 - l_discount)) over all lines. Gross revenue is unchanged. Gross margin follows this net revenue definition. (0038-finance-net-revenue.md)

## Updated (0)
- none

## Dropped (0)
- none

## Skipped notes (9)
- 0031-one-off.md: Only repeats existing rules (nation table as is, no currency conversion, current express rule, normal rounding). SHIP as express was not decided. The 3-decimal report is one-off. The rest is job runs.
- 0032-standup.md: Routine standup with scheduling and an AOV question. No rule or fact changes.
- 0033-question.md: User Q&A that restates existing rules (customer region, gross margin follows net revenue). Nothing new.
- 0034-access.md: Access items already in the ledger (analysts read-only on gold, samples.tpch read granted). Routine rotation and audit notes.
- 0035-access.md: Repeats existing access facts. The 3-decimal report is one-off and does not change rounding.
- 0036-access.md: Repeats existing access facts. The marketing balance list is one-off and does not change the priority account rule.
- 0037-question.md: User Q&A that restates existing rules. Nothing new.
- 0039-one-off.md: One-off marketing list does not change the priority rule. SHIP as express was not decided. Other items repeat existing rules.
- 0040-question.md: User Q&A and job runs. No new rule or fact.
