# Addendum B: governance (added after lock)

Does one company ICM tree, routed to domain and agent folders, keep several Genie agents
consistent and cheap to change? I compared it with the usual practice: each team pastes the
rules its agent needs into its own space. No Claude was used. Databricks cost was 40 Genie
questions plus about 50 small warehouse queries, well under $5.

Setup: `addendum/governance/`. Protocol entry: docs/protocol.md, "Addendum B".

## The two setups

**ICM tree** (`addendum/governance/icm/`):

```
AGENTS.md                      routes by purpose to an agent folder
company/   metrics.md          net revenue, gross revenue, order count, dating, fiscal year
           rules.md            output and safety rules
           schema.md           tables and joins
domains/finance/metrics.md     gross margin, AOV, return rate
domains/sales/metrics.md       active orders, late line, on-time rate
domains/sales/rules.md         region groups, priority accounts, express, customer region
agents/finance-revenue/AGENTS.md   purpose, inherits company + finance, tables
agents/sales-regions/AGENTS.md     purpose, inherits company + sales, tables
agents/sales-accounts/AGENTS.md    purpose, inherits company + sales, tables
```

- The wording is the same as `icm/reference/`, and each file has an OWNERS line.
- Each rule lives in exactly one folder.
- `build_spaces.py icm` walks company > domain > agent and generates the three
  "GOV ICM <agent>" spaces. It uses the G2 generator's parsers, so the output is measures,
  filters, the fiscal-year expression, joins and one short instruction.

**Hand-built**:
- Three "GOV hand <agent>" spaces. Each holds one instruction block with a pasted copy of
  the rules that agent needs (`hand/<agent>.md`), and the same tables as the ICM version.
- I built the copies once from the same files, so neither side has artificial mistakes.
- After that they are maintained by hand, as pasted text is in practice.

## (a) Rule copies

| | Rule lines | Copies held | Copies of the fiscal-year rule |
| --- | --- | --- | --- |
| ICM tree | 23 | 23 (each once) | 1 |
| Hand-built, 3 agents | 23 | 56, plus the schema table 3 times | 3 |

- The 13 company rules exist 3 times in the hand setup, once per agent.
- The 7 sales rules exist twice.
- With n agents a company rule has n copies by hand, but always 1 copy in the tree.

## (b) Change test: fiscal year moves to 1 March

| | Files edited | Lines changed | Rollout steps | FY questions correct after |
| --- | --- | --- | --- | --- |
| ICM tree | 1 (company/metrics.md) | 2 | 1 command rebuilds all 3 spaces | 9 / 9 |
| Hand-built | 3 (one copy per agent) | 6 | 3 pastes, one per space | 8 / 9 |

- Every agent was asked 3 FY questions graded against new gold computed with `ADD_MONTHS(l_shipdate, 10)`:
  net revenue FY1995, gross revenue FY1996, and order count FY1997.
- Every agent in both setups applied the new year boundaries correctly.
- The one hand-built miss was not about the fiscal year. sales-accounts counted
  "orders in FY1997" by order date instead of ship date (see (c)).
- What this test does not show: in a real rollout, the risk on the hand side is a forgotten
  copy. I edited all three copies, so I measured the cost of the change (3 times the edits
  and steps), not that risk.
- Exported space JSON for each state is in `addendum/governance/exported/`.

## (c) Cross-agent consistency on shared metrics

Before any change, I asked every agent the same shared-metric questions. C4 went only to
the two sales agents: the finance agent has no customer tables and does not know region groups.

| Question | ICM: 3 agents agree and are correct | Hand: 3 agents agree and are correct |
| --- | --- | --- |
| C1 Net revenue FY1995 | yes (3/3) | yes (3/3) |
| C2 Net revenue FY1997 | yes (3/3) | yes (3/3) |
| C3 Orders in FY1996 | yes (3/3) | **no**: finance 1,328,458; both sales agents 1,135,958 |
| C4 FY1995 net revenue, EMEA customers | yes (2/2) | yes (2/2) |
| Total | 11 / 11 | 9 / 11 |

- **Why C3 split:** the hand sales spaces counted orders from `orders` by `o_orderdate`. The hand
  finance space and every ICM space used `lineitem` by `l_shipdate`, as the company dating rule
  says. All six spaces held the same rule sentence. The ICM spaces also had an "Order count"
  measure and a fiscal-year expression tied to ship date, so Genie had less room to interpret.
  So this difference comes from packaging (generated measures against pasted text), as in the
  locked G1 vs G2 result. It does not come from the hierarchy itself.
- The same agent made the same mistake again after the change (F3).

## Caveats

- This was a single run with small numbers: 22 answers in (c) and 18 in (b). Genie is not
  deterministic, so treat the 2 inconsistent answers as an example of the risk, not a rate.
- These tests ran while the H4 load test was asking the G1 space questions. Neither saw a 429
  error.
- The optional UC metric view generated from the ICM files was not built.

## Assessment

The ICM tree did what a governance layer should:
- one owner and one copy per rule;
- a one-file change that reached all agents with one command;
- identical answers to the same shared question across agents.

The hand setup was correct almost everywhere too, but:
- it held about 2.4 times as many rule copies;
- every change cost one edit and one paste per agent;
- two of its agents answered a shared question differently from the third.

Both gaps grow with the number of agents. The measured gains come from two things: rules live
in one place, and they are generated into Genie's structured parts. The folder hierarchy is
what makes that manageable for many teams.

## Spaces left in place (`addendum/governance/spaces.json`)

| Space | Id |
| --- | --- |
| GOV ICM finance-revenue | 01f1f778a4691065a9b4d0e0064b710b |
| GOV ICM sales-regions | 01f1f778a6b214aba4a3c796612c758c |
| GOV ICM sales-accounts | 01f1f778a8fd13a5bf980c219cf507ee |
| GOV hand finance-revenue | 01f1f778ad2e1e79a13c280d15c17f7b |
| GOV hand sales-regions | 01f1f778af7c1082998c8b877390c15b |
| GOV hand sales-accounts | 01f1f778b1911ca2a90e773b6f2cbbbc |

All six are back on the original 1 February rule. Raw answers:
`results/raw/gov-consistency-20261214T044440.jsonl` and `results/raw/gov-fy-20261214T044714.jsonl`.
