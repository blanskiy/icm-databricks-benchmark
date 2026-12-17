---
title: Who owns a business rule
domain: Company
synonyms: [rule owner, metric owner, change a definition]
certified: yes
---
Every business rule lives in one plain-text file in Git, and each file has one owner.

| Rule | File | Owner |
| --- | --- | --- |
| Metrics | metrics.md | Finance |
| Fiscal year, region groups, segments | dimensions.md | Finance and Sales |
| Answer rules | instructions.md | Analytics |
| Domains and certification | domains.md, assets.md | Data governance |

To change a definition, open a pull request on that file. Pages, metric views and the Genie Agent are generated from it.
