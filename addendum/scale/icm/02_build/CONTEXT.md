# 02_build: plan to SQL

## Inputs
- Reference: ../reference/rules.md, ../reference/schema.md, and the files plan.md names on its FILES line
- Working: ../01_plan/output/plan.md

## Process
1. Write one SQL query for the plan. Take every metric definition, filter and fiscal-year expression from the loaded reference files, word for word.
2. Run it with the SQL tool.
3. Save the query and the result. Always finish with the final JSON, also after a review sends the query back.

## Outputs
- output/query.sql
- output/result.json

## Verify
- The query runs without error.
- Every rule in rules.md that applies is followed.
