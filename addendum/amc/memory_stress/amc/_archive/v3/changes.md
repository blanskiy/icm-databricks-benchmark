# Changes in checkpoint v3

Risk: **review**

Rolls up 10 files, through 0030. checkpoint.md is about 373 of 2000 tokens.

## Added (2)
- F031: A bulk line is a line with l_quantity of 45 or more (new definition from operations). (0025-ops-bulk-lines.md)
- F036: The fiscal year starts on 1 April, not 1 February. FY1995 runs from 1994-04-01 to 1995-03-31. This replaces the February rule in metrics.md. (0030-finance-fiscal-april.md)

## Changed (0)
- none

## Superseded (0)
- none

## Dropped (8)
- F027: Access requests note 2026-02-02: audit log review, service principal rotation, and a samples.tpch read grant via the analysts group (already covered by F005), plus job runs.. Why: routine, no lasting effect
- F028: Ad hoc requests note 2026-02-03: repeats existing rules (Egypt follows nation table, normal rounding, no currency conversion, samples.tpch read via analysts group); calendar vs fiscal year slip fixed with no rule change.. Why: routine, no lasting effect
- F029: Planning note 2026-02-04: forecast view, data dictionary page, 2 AM nightly job and alerting thresholds are open ideas with no decisions; AOV question answered from metrics.md.. Why: routine, no lasting effect
- F030: Planning note 2026-02-05: repeated open ideas with no decisions; top 10 nations answer matches existing rule (order by metric, ties by key).. Why: routine, no lasting effect
- F032: Run log 2026-02-09: data quality check passed, nightly jobs ran, orders extract retry succeeded, warehouse auto-stopped as configured.. Why: routine, no lasting effect
- F033: User questions 2026-02-10: answers given from existing rules (ship vs order date, AOV, gross margin, customer region); no change.. Why: routine, no lasting effect
- F034: Planning note 2026-02-11: repeated open ideas, backlog grooming and an orders extract retry; no decisions.. Why: routine, no lasting effect
- F035: Run log 2026-02-12: row counts match source, a test query timed out, orders extract retry succeeded; calendar vs fiscal year slide fixed with no rule change.. Why: routine, no lasting effect
