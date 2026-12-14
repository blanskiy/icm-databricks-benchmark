# ICM map: TPC-H analytics agent

This folder is the ICM arm under test. Read this first.

## What this agent does
Answers business questions about the TPC-H sample data with correct SQL and a short answer.

## Stages
| Stage | Job | Reads | Writes |
| --- | --- | --- | --- |
| 01_plan | Turn the question into a plan: metric, tables, filters | 01_plan/CONTEXT.md, reference/metrics.md | 01_plan/output/plan.md |
| 02_build | Write and run the SQL | 02_build/CONTEXT.md, plan.md, reference/schema.md, reference/rules.md | 02_build/output/query.sql, result.json |
| 03_review | Check the SQL against the rules and metric definitions, then answer | 03_review/CONTEXT.md, query.sql, result.json, reference/rules.md, reference/metrics.md | 03_review/output/answer.md |

## Rules
- Load only the files a stage lists.
- Every output is plain text a human can read.
- Fix the reference file, not just the output.
