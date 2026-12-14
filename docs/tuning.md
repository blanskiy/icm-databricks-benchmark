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

### Round 1 result, dev, 1 repeat

| Arm | Dev accuracy |
| --- | --- |
| mono | 15/15 |
| rag | 12/15 |
| icm | 15/15 |
| G1 | 15/15 |
| G2 | 14/15 |

rag still missed the returned-lines rule (dev-06, dev-07, dev-10). G2 dev-06 averaged
`orders.o_totalprice` instead of using its AOV measure.

## Round 2 (last round; mono, icm and G1 frozen after round 1)

### rag: hybrid retrieval (agents/baseline_rag/agent.py)
Keeps the top 8 chunks by embedding, and always adds every chunk whose name appears in
the question. A chunk's names are its metric name (first cell of a metrics row, with
any "(abbreviation)" also a name) or its rule headings (`## heading` and `**Label:**`
rule labels). Question and names get the same normalization (lower case, words only,
crude singular). One generic hop on top of what was asked for: a matched metric row
whose own text names another metric pulls that row in too, because gross margin and
AOV are defined from net revenue and the misses were exactly those. No fixed sections.

### G2: measures easier to pick (genie/icm_built/build.py)
Each measure keeps its metrics.md name as display name and now gets synonyms from that
name ("Average order value (AOV)" -> "average order value", "aov"). The closing
instruction now says a named metric must use the measure with that name or synonym and
never be recomputed from raw columns. The fiscal-year line is shortened to one clause.

### Round 2 result, dev, 1 repeat

| Arm | Dev accuracy |
| --- | --- |
| rag | 15/15 |
| G2 | 15/15 |

All five arms are now frozen (tag `protocol-locked`).
