# Changes in checkpoint v4

Risk: **review**

Rolls up 10 notes, through 0040. 9 ops. Topics touched: lines, team_ops. checkpoint.md is about 770 of 2000 tokens.

## New topics (0)
- none

## Added (1)
- F0018 lines/discounted_line: Discounted line = line with l_discount >= 0.08 (SQL: l_discount >= 0.08). Final definition per pricing. (0035-pricing-discounted-lines.md)

## Updated (1)
- team_ops/access.samples_tpch: was 'Read access to samples.tpch is granted through the analysts group (Ana, Priya, Sofia, Dana, Lee, Omar).' [F0017], now 'Read access to samples.tpch is granted through the analysts group (Ana, Priya, Sofia, Dana, Lee, Omar, Ken, Mia).' [F0019]. Why: Ken (2026-02-18) and Mia (2026-02-26) were granted read access through the analysts group. (0033-access.md, 0039-access.md)

## Dropped (0)
- none

## Skipped notes (7)
- 0031-question.md: Restates existing rules (customer region, net-of-returns margin, top-N ties, ship vs order date). Job table is routine. AOV definition is not in the note.
- 0032-standup.md: Standup logistics, laptop policy, and a repeat of the ship vs order date explanation. Job table is routine.
- 0034-run-log.md: Data quality pass, warehouse auto-stop, a network-blip retry, and routine job runs. Dashboard secret rotation is already recorded.
- 0036-one-off.md: Egypt mapping, no-SHIP-as-express decision, currency rule, and customer-region answer are already in the ledger. The balance-over-9000 list is a one-off that does not change the priority rule.
- 0037-question.md: Repeats existing rules (gross margin, customer region, top-10 nations, AOV). Job table is routine.
- 0038-question.md: Repeats existing rules (ship vs order date, customer region, AOV, gross margin, top-10). Job table is routine.
- 0040-question.md: Repeats existing rules (gross margin, top-10, customer region, AOV, ship vs order date). Retry note and job table are routine.
