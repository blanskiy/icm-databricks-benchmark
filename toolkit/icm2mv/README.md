# icm2mv: business rules in Git → Unity Catalog metric views → Genie Agent

Keep your company's metrics, groupings and joins in a few plain Markdown files.
`icm2mv` turns them into Unity Catalog metric views and a Genie Agent that reads only those views.

Change a rule in the Markdown, run one command, and every view and the agent follow.

Why: in the [ICM on Databricks benchmark](../../README.md), a Genie Agent built this way scored
96.2% on 40 business questions, against 88.8% when the same rules were pasted into the agent by hand.
It was also the most consistent Genie setup (98% of questions got the same grade on both runs).
Details: [results/addendum_metric_views.md](../../results/addendum_metric_views.md).

```
semantic/  (Markdown in Git, one owner per file)
  sources.md       tables, grain, joins
  metrics.md       one SQL aggregate per metric
  dimensions.md    fiscal year, region groups, segments
  instructions.md  rules a metric view cannot hold
        │
        ▼  python icm2mv.py apply
Unity Catalog metric views  ──▶  Genie Agent (views only + short instruction)
```

## 15-minute quickstart

The example uses `samples.tpch`, the sample data that is in every Databricks workspace with Unity Catalog.

**You need:** a Databricks workspace with Unity Catalog, a SQL warehouse (serverless is fine),
a schema where you can create views, Python 3.10+, and the Databricks CLI.

**1. Get the tool (2 min)**

```bash
git clone https://github.com/blanskiy/icm-databricks-benchmark
cd icm-databricks-benchmark/toolkit/icm2mv
pip install -r requirements.txt
databricks auth login --host https://<your-workspace-url>
```

**2. Read the rules (3 min).** Open the files in `example/semantic/`. Each one is a short table
a business person can read. For example, one row of `metrics.md`:

| Metric | Table | SQL | Definition | Synonyms |
| --- | --- | --- | --- | --- |
| Net revenue | lineitem | `SUM(CASE WHEN lineitem.l_returnflag <> 'R' THEN lineitem.l_extendedprice * (1 - lineitem.l_discount) END)` | Money kept after discount. Returned lines excluded. | net sales, revenue |

**3. Check and preview, no workspace needed (1 min)**

```bash
python icm2mv.py check example/semantic
python icm2mv.py build example/semantic --target main.icm_demo   # writes out/*.sql and out/genie_space.json
```

`check` reports problems in plain words, such as an unknown table or a metric that cannot reach
a table through the joins.

**4. Create the views and the agent (1 min).** Find your warehouse id under SQL Warehouses,
in the warehouse's Overview tab. Use a schema you own instead of `main.icm_demo`.

```bash
python icm2mv.py apply example/semantic --target main.icm_demo --warehouse <warehouse-id> \
    --genie "Sales metrics (icm2mv)"
```

It creates `lineitem_metrics`, `orders_metrics` and `customer_metrics`, creates or updates the
Genie Agent, and then queries every measure once to prove the views work. On a serverless
warehouse the whole step took about 15 seconds. Only `build` writes `out/`; `apply` creates the objects directly.

**5. Ask Genie (3 min).** Open the agent under Genie and ask:
- "What was net revenue by region group in fiscal year 1995?"
- "Top 5 nations by gross margin in fiscal year 1996"
- "Return rate for express shipping, by fiscal year"

**6. Change a rule (3 min).** Your fiscal year now starts on 1 March. In `dimensions.md`,
change `ADD_MONTHS(lineitem.l_shipdate, 11)` to `ADD_MONTHS(lineitem.l_shipdate, 10)`.
Run step 4 again (about 15 seconds) and ask the same question: net revenue for fiscal 1995 moves, because the year now starts a month later. One line changed, and every view and the agent
follow. In Git, the change has an author, a review and a history.

## Use your own data

Copy `example/semantic/` and edit the five files. The rules of the format:

| File | Format |
| --- | --- |
| `sources.md` | A line `Source schema: catalog.schema`. A table `Table \| Grain \| Key \| Columns`: Columns become plain dimensions. A table `From \| To \| On` under Joins: each join is many-to-one, and the first path that reaches a table wins. |
| `metrics.md` | A table `Metric \| Table \| SQL \| Definition \| Synonyms`. Table is the grain the metric is counted at: one metric view is built per grain table. SQL is one aggregate expression. |
| `dimensions.md` | A table `Dimension \| SQL \| Definition`. A dimension is added to every view that can reach all the tables it uses. |
| `instructions.md` | Bullets. They become the Genie Agent's one text instruction. |
| `AGENTS.md` | Optional. A map of the folder and who owns each file. |

Write every column as `table.column`, using the table names from `sources.md`.
The tool rewrites them to the right join path inside each view.
Metric names can have spaces; query them as ``MEASURE(`Net revenue`)``.

## Put it in CI

Check the rules on every pull request, and deploy when a change merges:

```yaml
- run: pip install -r toolkit/icm2mv/requirements.txt
- run: python toolkit/icm2mv/icm2mv.py check semantic/
# on main only, with a service principal:
- run: python toolkit/icm2mv/icm2mv.py apply semantic/ --target prod.metrics --warehouse $WAREHOUSE_ID --genie "Sales metrics"
```

## What it does not do

- **Permissions.** Grant `SELECT` on the views to your users. Unity Catalog enforces access, not this tool.
- **Pages.** Databricks Pages (business glossary) feed Genie One, not a single Genie Agent. Definitions
  go into the metric view and measure comments instead.
- **Output rules.** Rounding, tie-breaks and column order cannot live in a metric view. Put them in
  `instructions.md`. In the benchmark, every G3 miss was one of these.
- **Composite measures.** Each metric is written as a full expression, so a derived metric repeats
  the SQL of the one it builds on (see Gross margin in the example).

Metric views use YAML version 1.1 (synonyms need it). Use a recent SQL warehouse or Databricks Runtime 17.3+.

MIT license, like the rest of the repo.
