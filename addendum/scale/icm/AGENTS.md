# ICM map: TPC-H analytics agent (scale addendum, with routing)

A copy of icm/ with routing added. The reference folder is large (about 40k tokens), so no
stage reads all of it. Read this first.

## What this agent does
Answers business questions about the TPC-H sample data with correct SQL and a short answer.

## Stages
| Stage | Job | Reads | Writes |
| --- | --- | --- | --- |
| 01_plan | Pick the reference files the question needs (at most 3) and plan the query | AGENTS.md, 01_plan/CONTEXT.md, reference/index.md | 01_plan/output/plan.md (ends with a FILES line) |
| 02_build | Write and run the SQL | 02_build/CONTEXT.md, plan.md, reference/rules.md, reference/schema.md, the files plan.md names | 02_build/output/query.sql, result.json |
| 03_review | Check the SQL against the rules and the named definitions, then answer | 03_review/CONTEXT.md, query.sql, result.json, reference/rules.md, the files plan.md names | 03_review/output/answer.md |

## Routing
- reference/index.md lists every reference file and what it covers. 01_plan reads only the index.
- rules.md and schema.md are loaded by 02_build for every question. Name other files only when the question needs them.
- A file not named by 01_plan is never loaded.

## Rules
- Load only the files a stage lists.
- Every output is plain text a human can read.
- Fix the reference file, not just the output.
