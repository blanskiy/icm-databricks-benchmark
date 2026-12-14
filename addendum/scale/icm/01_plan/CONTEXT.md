# 01_plan: question to plan, with routing

## Inputs
- Reference: ../reference/index.md (only the index, not the files)
- Working: the user question

## Process
1. From the index, pick the files that hold the definitions this question needs. At most 3.
   rules.md and schema.md are always loaded later; do not count them.
2. Name the metric, the tables, the filters and the grain as far as the index lets you.
3. If the question is unclear, say what you assumed.

## Outputs
- output/plan.md: metric, tables, filters, grain, assumptions, and a last line
  `FILES: <file>, <file>` naming the chosen files.

## Verify
- Every named file appears in index.md. No more than 3 files.
