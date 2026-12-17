# Addendum: Ontology Manager governed from Git

Published as [Ontology as Code: Governing Databricks Ontology Manager from Plain-Text Files](https://medium.com/@blanskiy/ontology-as-code-governing-databricks-ontology-manager-from-plain-text-files-2a69c8d37557) (Medium, 17 Dec 2026).

Run on 17 December 2026 on the dev workspace (dbw-stihl-analytics).
Target schema `icm_bench.dev_blanskiy_bench`, prefix `dev_`.
All outputs are in `results/ontology/`. Raw MCP answers are in `results/ontology/raw/`.

## What was built

`toolkit/icm2ontology/icm2ontology.py` reads a few Markdown files in Git (`domains.md`,
`assets.md`, `pages/*.md`) plus the icm2mv semantic rules. One `apply` command makes:

- 3 governed tags and 3 domains: dev_Company, dev_Finance, dev_Sales
- 3 metric views, each tagged with its domains, `icm_managed`, and certification where all its metrics are certified
- 1 Genie Agent, "[dev] Sales and finance metrics", tagged with its domains and as certified
- 17 Pages: one per metric and dimension, one for the answer rules, two hand-written

`plan` shows what would change. `drift` lists changes made outside Git.

## Setup cost

- One command created 27 objects (3 tags, 3 domains, 3 views, 1 Genie Agent, 17 Pages) and set 11 view tags.
- It took 24 seconds (32 seconds with the check queries on each view).
- Plan 1 listed 39 actions. Each would be a separate set of clicks in the UI.
- One step failed on the first run: tagging the new Genie Agent (bug 2 below). A second apply finished it in 11 seconds.
- One step still needs the UI: certifying Pages and linking a Page's Sources and Related assets. The Pages API has no field for these yet.

## Idempotency

After apply, plan 2 shows no Page, domain or tag changes and no drift.
It still lists 5 steps that always run: refreshing the 3 metric views and updating the Genie Agent and its tags.
Getting there took one fix (bug 1 below). Before the fix, every apply left the views untagged.

## Retrieval before and after

`ontology_search` (Genie One MCP), one business question per concept, 15 concepts.

| | Generated Page returned | Rank |
| --- | --- | --- |
| Before | 0 of 15 | |
| After (15 minutes) | 13 of 15 | rank 1 every time |

The two misses:
- "Can I trust return numbers for 1997?" returned Return rate, Answer rules and On-time rate, not the TPC-H sample data Page.
- "How should I round money in an answer?" returned nothing at all.

I did not change the Page text to fit the test.

## Genie One accuracy before and after

15 dev questions, graded against gold rows.

| | Correct |
| --- | --- |
| Before | 15 of 15 |
| After | 15 of 15 |

The baseline was already perfect. Genie One routed 14 of 15 questions to the existing
"ICM bench G2 ICM-built" Genie space, and 1 to "GOV ICM sales-accounts". So this test cannot show a gain in accuracy.
It does show that the new objects did not hurt answers.
One change is visible: 2 of 15 answers now cite a generated Page (Priority account). Before, none cited a Page. All answers cited learned snippets, both before and after.

## Drift test

I made 3 edits outside Git through the REST API, standing in for UI edits:
(a) the Net revenue Page body now says "Returned lines included.",
(b) the dev_Sales domain description says "Edited in the UI",
(c) a new DRAFT Page "Churn" in dev_Sales.

- `drift` found all 3 and exited with code 2. `--write` saved Churn as a proposal file (`results/ontology/proposal_churn.md`).
- `apply` restored (a) and (b) in 18 seconds. The second drift showed only the Churn draft, which apply does not touch.
- I deleted the Churn Page. Drift was then clean.
- I ran the same test again after bug 3 was fixed, with the same result.

## Change cost

The change: fiscal year offset 11 to 10 months in `toolkit/icm2mv/example/semantic/dimensions.md`.

- Files touched: 1. Lines changed: 1.
- Plan: 1 Page edit (Fiscal year), plus the 5 steps that always run.
- Apply: 14 seconds (21 seconds with the view checks, 24 seconds wall clock).
- The Fiscal year Page body now showed `ADD_MONTHS(lineitem.l_shipdate, 10)`.
- Net revenue by fiscal_year on `dev_lineitem_metrics` changed. Fiscal 1995 went from 82,704,442,934 to 82,707,456,799, and fiscal 1992 went from 0.87 billion to 3.31 billion.
- I reverted the file and applied again.

## Bugs fixed

1. View tags were lost on every apply. `CREATE OR REPLACE VIEW` drops tags. Tags were separate plan steps, so a run that saw them present skipped them, then the replace removed them. The replace step now sets the tags again itself.
2. Tagging the new Genie Agent failed with "not found". A new space takes a few seconds to appear in `list_spaces`. The tool now uses the id that the create call returns and retries the lookup.
3. A change made in Git was reported as drift ("body changed outside Git"). Each Page footer now carries a short `rev` hash of what apply wrote. If the live Page still matches its rev, the difference came from Git. The first apply after this fix rewrote all 17 Page footers and listed them once as drift.
4. Page footers named a path like `../../../icm2mv/...`. They now name the path in the repo, such as `toolkit/icm2mv/example/semantic/metrics.md`.

Fixes in `addendum/ontology/measure.py`, to match the live Genie One MCP server:
- The `mcp` 2.x client has a new transport function and attribute names.
- `ontology_search` takes `user_question` and `search_query`, not `query`.
- `genie_poll_response` answers in markdown text. The finished answer can carry a different conversation id.
- `genie_get_query_result` says "this response has none" when Genie One answered through a Genie space. Grading now falls back to the result table in the answer text.

Tests: `tests/test_icm2ontology.py` went from 7 to 12 tests, and all pass.

## What failed or needed manual UI work

- Certifying Pages and linking Sources and Related assets still need the UI.
- Learned snippets cannot be written. They appeared in nearly every Genie One answer.
- A domain description changed in Git shows as drift until applied, because domains have no footer to carry a rev.
- Genie One did not route any question to the new "[dev]" Genie Agent. It kept using the existing G2 space.

## Cost

This was warehouse time only: plan, apply, view checks and the fiscal year queries, plus Genie One's own queries.
System billing had no rows for the run yet when I checked, because billing data arrives a few hours late.
To fill this in later, run `python results/ontology/cost_query.py`.
