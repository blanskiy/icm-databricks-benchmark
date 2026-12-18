# Changes in checkpoint v5

Risk: **review**

Rolls up 10 files, through 0050. checkpoint.md is about 562 of 3000 tokens.

## Added (1)
- F037: Express shipping: only ship modes AIR and REG AIR count as express. The FOB addition of 2026-02-03 (note 0022) was reverted on 2026-03-10 by sales ops because the carrier contract fell through. Standard shipping is everything else. (0047-sales-ops-express-revert.md)

## Changed (1)
- F012: was 'Analysts have read-only access to the gold schema. Write access requests were denied on 2026-01-14, 2026-01-23 (Omar), 2026-02-12 (Priya), 2026-02-13 (Tom), 2026-02-19 (Raj), 2026-02-20 (Raj) and 2026-02-23 (Mia).', now 'Analysts have read-only access to the gold schema. Write access requests were denied on 2026-01-14, 2026-01-23 (Omar), 2026-02-12 (Priya), 2026-02-13 (Tom), 2026-02-19 (Raj), 2026-02-20 (Raj), 2026-02-23 (Mia), 2026-03-09 (Ana) and 2026-03-12 (Tom).' (0008-access.md, 0015-access.md, 0029-access.md, 0030-access.md, 0034-access.md, 0035-access.md, 0036-access.md, 0046-access.md, 0049-access.md)

## Superseded (1)
- F024: Express shipping: ship mode FOB now counts as express, next to AIR and REG AIR (decided 2026-02-03, sales ops, because FOB lines go by the premium carrier since the new contract). Standard shipping is everything else, as before. Replaced by F037. Why: FOB-as-express change was reverted on 2026-03-10; express is back to AIR and REG AIR only.

## Dropped (7)
- F038: Questions 2026-03-02 (top 10 nations, dashboard differences, customer region) and job runs: routine, restates existing rules.. Why: routine, no lasting effect
- F039: Run log 2026-03-03: warehouse auto-stop, retry, job cost, euro request answered in dollars. Routine.. Why: routine, no lasting effect
- F040: Standup 2026-03-04: owner-tag reminder, 15-minute standups, coverage, customer region question. Routine.. Why: routine, no lasting effect
- F041: Run log 2026-03-05: retries, nightly job, auto-stop, Egypt follows nation table. Routine.. Why: routine, no lasting effect
- F042: Ad hoc requests 2026-03-06: SHIP as express (no decision), calendar vs fiscal year slide fixed, 3-decimal audit report, marketing balance list over 4,000, euro request. All restate existing rules; no change.. Why: routine, no lasting effect
- F043: Questions 2026-03-11 (top 10 nations, AOV, gross margin, region, dashboards, samples.tpch read access). Routine answers to existing rules.. Why: routine, no lasting effect
- F044: Standup 2026-03-13: laptop policy sent to IT, coverage, SQL style guide pairing, euro request answered in dollars. Routine.. Why: routine, no lasting effect
