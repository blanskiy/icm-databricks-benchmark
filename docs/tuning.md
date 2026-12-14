# Tuning log

Protocol (docs/protocol.md): 2 tuning rounds per arm, on the dev split only. Each arm
changes only its own packaging or code, based on its own dev failures. No edits to
icm/reference/*.md (they feed every arm), no question-specific hints, nothing copied
from gold SQL.

## Baseline (round 0), dev, 1 repeat

| Arm | Dev accuracy |
| --- | --- |
| mono | 12/15 |
| rag | 9/15 |
| icm | 4/15 |
| G1 Genie hand-built | 15/15 |
| G2 Genie ICM-built | 14/15 |

Graded before the pre-test changes in docs/protocol.md (questions now name their
columns; labels compare case-insensitively).

## Round 1

### mono: no change
Its three baseline misses were an extra column, a missing column and label case. The
question wording and grading changes in docs/protocol.md address those; the prompt
wrapper is left as it was.

### rag: TOP_K 5 -> 8 (agents/baseline_rag/agent.py)
Five of six misses lacked the "returned lines excluded" net-revenue definition, and one
used calendar year: the needed chunks were not in the top 5 of 17. Raising TOP_K is the
generic fix (no hand-picked sections). It moves RAG closer to mono: 8 of 17 chunks is
about half the reference text.

### icm: fix the stage contracts (icm/0X_*/CONTEXT.md, icm/AGENTS.md, agents/icm_staged/agent.py)
Finding for the write-up: **the first version of the ICM contracts failed by design.**
03_review read only rules.md, so its "never guess a definition" rule made it reject
correct queries as using undefined terms ("net revenue", "fiscal year"), and the
rebuild then dropped the correct definitions. In the dev-01 trace the first build was
exactly right (75,075,371,061.87) and the review sent it back. 11 of 15 dev questions
went through a review FIX; 3 rebuilds ended with no final JSON.

Changes:
- 03_review now lists reference/metrics.md as an input and checks metric and time
  definitions against it; the code loads it (the map in AGENTS.md updated to match).
- 02_build keeps plan.md's metric definition, filters and fiscal-year expression
  exactly (dev-10 lost the fiscal year in build with no review involved).
- 02_build always ends with the final JSON, also after a review FIX; the code asks
  once more for the JSON if the build reply has none (noted as `json_retry`).

### G2: stronger fiscal-year instruction (genie/icm_built/build.py)
dev-10 filtered "1993" as a calendar date range instead of using the space's own
fiscal_year expression. The generated instruction now replaces the plain
"'Year' means fiscal year" line with an IMPORTANT line that names the generated
expression and forbids calendar date ranges for a year. Still generated from
metrics.md: the expression text comes from its Time section.

### G1: no change
