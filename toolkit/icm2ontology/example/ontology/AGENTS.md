# Ontology: TPC-H sample company

This folder is the one source for the company's ontology in Databricks.
`icm2ontology` turns it into domains, Pages, domain tags, certification, metric views
and a Genie Agent. Ontology Manager then shows the result. Do not edit there; edit here.

| File | What it holds | Who owns it |
| --- | --- | --- |
| domains.md | The business domains: name, subtitle, description | Data governance |
| assets.md | Which metric, dimension and agent belongs to which domain, and what is certified | Data governance |
| pages/*.md | Business concepts that are not a metric or a dimension | The domain's owner |
| ../../../icm2mv/example/semantic/ | Metrics, dimensions, joins, answer rules (read by icm2mv too) | Finance, Sales, Data engineering |

Rules:
- Each fact lives in one file. A metric's definition lives in `metrics.md` only. Its Page is generated.
- Every metric and dimension needs a domain in `assets.md`. `check` fails if one is missing.
- Changes go through a pull request. `plan` shows what will change before `apply` runs.
