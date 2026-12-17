# icm2ontology: govern Ontology Manager from files in Git

Article: [Ontology as Code: Governing Databricks Ontology Manager from Plain-Text Files](https://medium.com/@blanskiy/ontology-as-code-governing-databricks-ontology-manager-from-plain-text-files-2a69c8d37557) (Medium, 17 Dec 2026)

Databricks Ontology Manager (GA December 2026) shows your Unity Ontology: domains, Pages,
metric views, certified assets and Genie Agents. You can build all of it by clicking in the UI.
`icm2ontology` builds it from a few Markdown files instead. Git is the one source.
Ontology Manager is where you browse each domain's Pages, metric views and Genie Agents,
check what is certified, review draft Pages that agents save, and certify Pages.

```
example/ontology/  (Markdown in Git)
  domains.md     the business domains
  assets.md      which metric, dimension and agent sits in which domain; what is certified
  pages/*.md     business concepts that are not a metric or a dimension
  + the icm2mv semantic folder: metrics, dimensions, joins, answer rules
        │
        ▼  python icm2ontology.py apply
governed tags + domains, metric views (tagged), Genie Agent (tagged), Pages
```

Each fact lives once. A metric's definition lives in `metrics.md`; its Page is generated from it.
`check` fails if a metric has no domain, or if two files define the same Page.

## Commands

```bash
pip install -r ../icm2mv/requirements.txt
databricks auth login --host https://<your-workspace-url>

python icm2ontology.py check example/ontology
python icm2ontology.py plan  example/ontology --target main.icm_demo --prefix dev_ --warehouse <id>
python icm2ontology.py apply example/ontology --target main.icm_demo --prefix dev_ --warehouse <id>
python icm2ontology.py drift example/ontology --target main.icm_demo --prefix dev_ --write
```

- `plan` reads the live state and lists every change. It changes nothing.
- `apply` makes the changes. It only edits what it made: Pages carry a footer, views carry
  the tag `icm_managed`. Anything else is reported, never deleted.
- `drift` lists live changes that are not in Git: a Page edited in the UI, a domain description
  changed, a draft Page an agent saved through the `ontology_create_page` MCP tool.
  `--write` saves unknown Pages as `proposals/*.md`, so you can review them as files.
  Exit code 2 means drift was found, so a scheduled job can alert.
  Each generated Page's footer carries a short `rev` hash of what apply wrote. If the Page still
  matches its rev, a difference came from Git and is a normal edit. If not, someone changed the
  Page outside Git. Domains have no footer, so a description changed in `domains.md` also shows
  as drift until you apply it.
- Every apply replaces the metric views. `CREATE OR REPLACE` drops view tags, so the same step
  sets the domain and certification tags again.

## Needs

- `MANAGE DISCOVER` (account and workspace admins have it) to create domains and Pages.
- `ASSIGN` on the governed tags, and `CREATE TABLE` in the target schema.
- Domains and Pages are account-level. Use `--prefix dev_` to keep test domains apart.

## What still needs the UI

- Certifying a Page, and linking a Page's Sources and Related assets. The Pages API has no
  field for them yet. `plan` lists this as a manual step.
- Learned snippets. Databricks builds them from your assets and query history; you cannot
  write them. Fix the asset they come from, or let a certified Page outrank them.
