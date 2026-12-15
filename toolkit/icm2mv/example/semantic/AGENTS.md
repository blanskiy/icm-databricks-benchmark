# Semantic rules: TPC-H sample company

This folder is the single source of truth for the company's business definitions.
`icm2mv` turns it into Unity Catalog metric views and a Genie Agent.

| File | What it holds | Who owns it |
| --- | --- | --- |
| sources.md | Tables, their grain, and how they join | Data engineering |
| metrics.md | Every business metric, as one SQL aggregate | Finance |
| dimensions.md | Business groupings: fiscal year, region groups, segments | Finance + Sales |
| instructions.md | Rules a metric view cannot hold: output format, wording, safety | Analytics |

Change a rule here, run `icm2mv apply`, and every view and the Genie Agent follow.
