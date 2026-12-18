# Changes in checkpoint v26

Risk: **review**

Rolls up 10 files, through 0260. checkpoint.md is about 1129 of 2000 tokens.

## Added (0)
- none

## Changed (2)
- F031: was 'A bulk line is a line with l_quantity of 45 or more (new definition from operations).', now 'A bulk line is a line with l_quantity of 40 or more (was 45), decided by ops on 2027-01-01.' (0025-ops-bulk-lines.md, 0260-ops-bulk-40.md)
- F123: was 'Ops proposed lowering the bulk line threshold to 30 (2026-08-21). Not decided; the bulk line rule stays at l_quantity of 45 or more (see F031).', now 'Ops proposed lowering the bulk line threshold to 30 (2026-08-21). The proposal was not adopted. Ops decided on 2027-01-01 to set it at 40 instead (see F031).' (0165-ops-bulk-proposal.md, 0260-ops-bulk-40.md)

## Superseded (0)
- none

## Dropped (9)
- F152: Run log 2026-12-21: warehouse auto-stop, orders extract retry after a network blip, and a write-access request denied again (existing rule).. Why: routine, no lasting effect
- F153: Standup 2026-12-22: demo moved, SQL style guide pairing, service principal rotated.. Why: routine, no lasting effect
- F154: Access requests 2026-12-23: write access to gold denied, samples.tpch read granted via the analysts group (existing rules).. Why: routine, no lasting effect
- F155: Standup 2026-12-24: standup length, SQL style guide pairing, query tagging reminder, data quality check passed.. Why: routine, no lasting effect
- F156: User questions 2026-12-25 restated existing rules (top-N ties, gross margin follows net revenue, customer region, ship vs order date) with no change.. Why: routine, no lasting effect
- F157: Run log 2026-12-28: orders extract retry, test query timeout, DBU cost within limit, calendar vs fiscal year slide fixed with no rule change.. Why: routine, no lasting effect
- F158: Ad hoc 2026-12-29: marketing 6,000 balance list was a one-off, Egypt follows the nation table, write access denied (existing rules, no change).. Why: routine, no lasting effect
- F159: Run log 2026-12-30: data quality passed, nightly revenue job ok, auto-stop, orders extract retry, dashboard date-basis question explained.. Why: routine, no lasting effect
- F160: Ad hoc 2026-12-31: Egypt follows the nation table, no currency conversion, marketing 6,500 balance list was a one-off (existing rules, no change).. Why: routine, no lasting effect
