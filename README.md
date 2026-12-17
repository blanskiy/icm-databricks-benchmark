# ICM on Databricks: an open benchmark

Does ICM make AI agents on Azure Databricks better, cheaper or faster?
This repo tests it. The result may prove ICM or question it. Both get published.

> **Read the article:** [Interpretable Context Methodology for Enterprise AI Agents: An Empirical Evaluation on Azure Databricks](https://medium.com/@blanskiy/icm-for-enterprise-ai-agents-an-empirical-evaluation-on-azure-databricks-48c1d9aeaf77) (Medium, 15 Dec 2026)
>
> **Part 2:** [Ontology as Code: Governing Databricks Ontology Manager from Plain-Text Files](https://medium.com/@blanskiy/ontology-as-code-governing-databricks-ontology-manager-from-plain-text-files-2a69c8d37557) (Medium, 17 Dec 2026). Tool: [toolkit/icm2ontology](toolkit/icm2ontology/), results: [results/addendum_ontology.md](results/addendum_ontology.md)

> **Status:** complete. Results are in [results/](results/), starting with [results/test_summary.md](results/test_summary.md). Protocol: [docs/protocol.md](docs/protocol.md).

## Reuse it: icm2mv

[`toolkit/icm2mv`](toolkit/icm2mv/) is a standalone tool from this study. It turns business rules kept
in Markdown into Unity Catalog metric views and a Genie Agent. It has a 15-minute quickstart on the
`samples.tpch` data that every workspace has.

## What is ICM?

ICM (Interpretable Context Methodology) is a way to organize agent context as plain files and folders.
Each stage does one job, loads only what it needs, and writes a text output a human can review.
Source: Van Clief and McDermott, *Interpretable Context Methodology*, arXiv:2603.16021 (2026).

## The question

Same questions. Same data. Same rules. Only the way context is organized changes.

| Track | Arm | How it works |
| --- | --- | --- |
| Genie Agents | G1 Hand-built | Genie Agent set up the usual way in the UI. All instructions in one block. |
| Genie Agents | G2 ICM-built | Genie Agent built from ICM reference files in Git and deployed with a bundle. |
| Code agents (Claude) | A Monolithic | One agent, one big system prompt with all rules. |
| Code agents (Claude) | B RAG | One agent, rules retrieved from Vector Search per question. |
| Code agents (Claude) | C ICM staged | Staged agent. Each stage loads its contract plus the files it names. |

## What we measure

| Dimension | Metric |
| --- | --- |
| Quality | Execution accuracy (run the SQL, compare to gold result), judge scores, consistency |
| Performance | Latency p50 and p95, calls per task |
| Cost | Tokens per task, dollars per task, **dollars per correct answer** |
| Scalability | Throughput and errors at 1, 5, 10 concurrent users; accuracy as rules grow |
| Change cost | Files touched and regressions after 5 planned rule changes |

Tracing uses MLflow 3. Cost comes from Databricks system tables.

## Data

Public data only: the built-in `samples.tpch` catalog. No client data.

## Repo layout

```
databricks.yml      Declarative Automation Bundle (dev target)
icm/                ICM files: AGENTS.md, stage contracts, reference rules
genie/              Genie Agent definitions (hand-built export, ICM-built)
agents/             Code agents: baseline_mono, baseline_rag, icm_staged
eval/               Question sets, gold SQL, scorers, run scripts
analysis/           SQL over traces and system tables, charts
results/            Exported summaries per run (csv)
docs/               Protocol, decisions, article notes
```

## Run it yourself

You need an Azure Databricks workspace with Unity Catalog and serverless on.

```bash
databricks auth login --host https://<your-workspace>.azuredatabricks.net
databricks bundle validate -t dev
databricks bundle deploy -t dev
```

More steps land here as the build goes on.

## Fair-test rules

The short version. The full list is in [docs/protocol.md](docs/protocol.md).

1. Same model, settings, tools and rules text in every code-agent arm.
2. Prompt caching on wherever the model supports it.
3. Same tuning budget per arm, on a dev set. Results only from a separate test set.
4. Judges come from a different model family and do not see the arm.
5. Hypotheses are committed before the first full run. All results get published.

## License

[MIT](LICENSE)

Part of the [ai-architect-portfolio](https://github.com/blanskiy/ai-architect-portfolio).
