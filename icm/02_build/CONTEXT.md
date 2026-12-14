# 02_build: plan to SQL

## Inputs
- Reference: ../reference/schema.md, ../reference/rules.md
- Working: ../01_plan/output/plan.md

## Process
1. Write one SQL query for the plan. Keep its metric definition, filters and fiscal-year expression exactly as plan.md states them.
2. Run it with the SQL tool.
3. Save the query and the result. Always finish with the final JSON, also after a review sends the query back.

## Outputs
- output/query.sql
- output/result.json

## Verify
- The query runs without error.
- Every rule in rules.md that applies is followed.
