# Addendum C: Genie on metric views generated from ICM files (G3)

Question: Databricks recommends a governed semantic layer (Unity Catalog metric views) for
Genie. If the metric views are generated from the same ICM files, does the Genie Agent match
or beat G2, which got the same rules as Genie measures, filters and joins inside one space?
Setup and protocol entry: `genie/metric_view_built/` and docs/protocol.md, "Addendum C".
The locked arms are unchanged.

## Setup

`genie/metric_view_built/build.py` reads `icm/reference/*.md` with the G2 parsers and
creates three metric views in `icm_bench.dev_blanskiy_bench`:

| Metric view | Source | Joins | Measures | Rule dimensions |
| --- | --- | --- | --- | --- |
| `g3_lineitem_metrics` | lineitem | orders > customer > nation > region; supplier; partsupp; part | Net revenue, Gross revenue, Gross margin, AOV, On-time rate, Return rate, Late lines | fiscal_year, region_group, shipping_class, priority_account |
| `g3_orders_metrics` | orders | customer > nation > region | Order count, Active orders | region_group, priority_account |
| `g3_customer_metrics` | customer | nation > region | Customer count | region_group, priority_account |

- Every schema column not used inside a measure is a plain dimension.
- Measures carry the metrics.md definition as a comment, plus name synonyms.
- The generated SQL is in `genie/metric_view_built/views/`.
- Before any Genie run, I queried the views directly. Net revenue by region group, gross margin
  and the priority-account count all matched the gold values exactly.

The Genie space "ICM bench G3 metric views" (`01f1f7d7a3341ea38869ee62e8a43274`):
- has only the three metric views as data sources: no tables and no pasted rules;
- uses G2's one short instruction, with two lines adapted: the fiscal-year line names the
  `fiscal_year` dimension, and the closing line names `MEASURE()`.

**Pages were not generated.** A Page must belong to an account-level domain, and the docs
describe no way to attach Pages to a Genie space. (Pages feed Genie One through the Genie Ontology.)
Term definitions therefore sit in the metric view comments.

## Results (test, 40 questions x 2 repeats)

| Arm | Accuracy (95% CI) | Consistency | Avg s | p95 s | Always wrong | Flaky |
| --- | --- | --- | --- | --- | --- | --- |
| G1 hand-built (pasted rules) | 88.8% (78.8-96.2) | 92% | 16.8 | 24.7 | test-11, 35, 36 | test-08, 13, 14 |
| G2 ICM-built (measures in the space) | 96.2% (91.2-100) | 92% | 16.4 | 25.2 | none | test-12, 21, 38 |
| **G3 ICM-built metric views** | **96.2%** (90.0-100) | **98%** | 19.2 | 25.6 | test-28 | test-23 |

The G1 and G2 rows are the locked test run. Dev crash check (15 x 1, no tuning): 14/15.

## The misses

- **test-28** (top market segment by net revenue, FY1994), both repeats. Genie picked the
  right segment and the right fiscal year, but did not round. It returned 16641184907.1150
  against gold 16641184907.12. The difference is exactly 0.005, the grader's limit, so it counts
  as wrong. The rounding rule was in the instruction, but a metric view cannot hold it.
- **test-23** (monthly net revenue, FY1996), one repeat out of two. Genie grouped by
  `date_trunc('MONTH', ...)` instead of the asked `yyyy-MM` text, so the rows did not match.
  The same happened on dev-11.

Both misses are output-format rules (rounding, month format). Neither is a definition error.
Every metric definition, fiscal-year filter, region group, priority-account filter and
customer-region join was right in all 80 answers.

## What metric views could and could not hold

Held as structure (Genie could not get them wrong):
- every metric, including AOV and gross margin with the partsupp join;
- the "exclude returned lines" condition inside each measure;
- the fiscal year as a dimension;
- region groups, express shipping and priority accounts as dimensions;
- the customer-region rule, since nation and region are reachable only through the order's customer.

Not expressible in a metric view (left to the one instruction):
- rounding;
- top-N tie-breaks;
- returning only the asked columns;
- "year means fiscal year unless the question says calendar year";
- "orders placed" means order date;
- read-only safety.

Pages would add the vocabulary, but not these rules either.

## Assessment

- **Accuracy and consistency.** Metric views generated from ICM files are at least as good a
  Genie source as G2's in-space measures: the same accuracy (96.2%), and the most consistent
  Genie arm so far (98%). It is 2.8 s slower on average, probably because of the larger joined
  views.
- **The added value is reach.** The same definitions now live in Unity Catalog, where SQL
  users, dashboards and other agents can query them through `MEASURE()`. With G2, they live
  only inside one Genie space.
- **Metric views plus ICM, not instead of it.** The ICM files stay the readable source in Git,
  and one script turns them into metric views. The rules a metric view cannot hold (output
  format, ties, how to read a question) still need the short instruction. That is exactly
  where both G3 misses happened.

Cost: Genie questions and small warehouse queries only, no Claude.
Raw rows: `results/raw/g3-dev-genie-20261214T160248.jsonl` and
`results/raw/g3-test-genie-20261214T160914.jsonl`.
