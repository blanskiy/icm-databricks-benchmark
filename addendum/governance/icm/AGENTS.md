# Company ICM: entry point for every analytics agent

OWNERS: data platform lead (structure), finance controller (company rules)

Every enterprise agent starts here. Find the agent by purpose, then load its folder's
AGENTS.md. Each agent inherits rules top-down: company, then its domain, then its own folder.
A rule lives in exactly one folder; lower levels add rules, they never restate or override one.

## Routing by purpose
| Purpose | Agent folder | Domain |
| --- | --- | --- |
| Revenue, margin, order value and returns for finance | agents/finance-revenue | domains/finance |
| Revenue and delivery by region and region group | agents/sales-regions | domains/sales |
| Priority accounts, market segments, express shipping | agents/sales-accounts | domains/sales |

## Inheritance
1. company/ (everyone): metrics.md, rules.md, schema.md
2. domains/<domain>/: metrics.md and/or rules.md
3. agents/<agent>/AGENTS.md: purpose and tables

## Policies
- Change a rule only in the folder that owns it; agents rebuild from the files.
- No rule is pasted into an agent space by hand.
- A new agent needs an AGENTS.md here and a row in the routing table.
