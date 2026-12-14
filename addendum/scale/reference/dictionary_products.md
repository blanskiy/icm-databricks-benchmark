# Data dictionary

Every column of the listed samples.tpch tables: type, meaning and typical values. Grain and joins are in schema.md. Locked definitions (net revenue, gross revenue, gross margin, order count, active orders, AOV, late line, on-time rate, return rate, fiscal year, region groups, priority accounts, express shipping, output rules) live in metrics.md and rules.md. Nothing in this file changes them; where a KPI here builds on one of them, use the metrics.md definition as written.

## part

One part in the catalog.

| Column | Type | Meaning | Typical values |
| --- | --- | --- | --- |
| `p_partkey` | BIGINT | Part key; primary key. | 1-200,000 |
| `p_name` | STRING | Part name made of five color words. | goldenrod lavender spring chocolate lace |
| `p_mfgr` | STRING | Manufacturer. | Manufacturer#1 to Manufacturer#5 |
| `p_brand` | STRING | Brand; five brands per manufacturer. | Brand#11 to Brand#55 |
| `p_type` | STRING | Three-word type: finish, material property, metal. | PROMO BURNISHED COPPER |
| `p_size` | INT | Size. | 1-50 |
| `p_container` | STRING | Container code. | SM CASE, MED BOX, LG PACK, JUMBO JAR, WRAP BAG ... |
| `p_retailprice` | DECIMAL(18,2) | List price. | 900-2,100 |
| `p_comment` | STRING | Free text. | random words |

### Usage notes for `part`

- `part.p_partkey` (key): Part key; primary key. Profile it with `SELECT p_partkey, COUNT(*) FROM samples.tpch.part GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Use it only to join; never sum or average a key. Owner: see org_and_ownership.md.
- `part.p_name` (code or text): Part name made of five color words. Profile it with `SELECT p_name, COUNT(*) FROM samples.tpch.part GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Compare exact upper-case values; trim is not needed. Owner: see org_and_ownership.md.
- `part.p_mfgr` (code or text): Manufacturer. Profile it with `SELECT p_mfgr, COUNT(*) FROM samples.tpch.part GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Compare exact upper-case values; trim is not needed. Owner: see org_and_ownership.md.
- `part.p_brand` (code or text): Brand; five brands per manufacturer. Profile it with `SELECT p_brand, COUNT(*) FROM samples.tpch.part GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Compare exact upper-case values; trim is not needed. Owner: see org_and_ownership.md.
- `part.p_type` (code or text): Three-word type: finish, material property, metal. Profile it with `SELECT p_type, COUNT(*) FROM samples.tpch.part GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Compare exact upper-case values; trim is not needed. Owner: see org_and_ownership.md.
- `part.p_size` (number): Size. Profile it with `SELECT p_size, COUNT(*) FROM samples.tpch.part GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Whole numbers; safe to sum. Owner: see org_and_ownership.md.
- `part.p_container` (code or text): Container code. Profile it with `SELECT p_container, COUNT(*) FROM samples.tpch.part GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Compare exact upper-case values; trim is not needed. Owner: see org_and_ownership.md.
- `part.p_retailprice` (money or rate): List price. Profile it with `SELECT p_retailprice, COUNT(*) FROM samples.tpch.part GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Aggregate it with SUM or AVG only as a metric definition says; round as rules.md says. Owner: see org_and_ownership.md.
- `part.p_comment` (code or text): Free text. Profile it with `SELECT p_comment, COUNT(*) FROM samples.tpch.part GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Compare exact upper-case values; trim is not needed. Owner: see org_and_ownership.md.

Quality notes for `part`: keys are never null; text columns are upper case where they hold codes; comment columns are synthetic text and carry no business meaning. Profile a column with `SELECT col, COUNT(*) FROM samples.tpch.part GROUP BY col ORDER BY 2 DESC LIMIT 20` before relying on its values.

## partsupp

One offer: a part from one supplier.

| Column | Type | Meaning | Typical values |
| --- | --- | --- | --- |
| `ps_partkey` | BIGINT | Part; joins part.p_partkey. | 1-200,000 |
| `ps_suppkey` | BIGINT | Supplier; joins supplier.s_suppkey. | 1-10,000 |
| `ps_availqty` | INT | Units available from this supplier. | 1-9,999 |
| `ps_supplycost` | DECIMAL(18,2) | Cost per unit from this supplier. Used in gross margin. | 1.00-1,000.00 |
| `ps_comment` | STRING | Free text. | random words |

### Usage notes for `partsupp`

- `partsupp.ps_partkey` (key): Part; joins part.p_partkey. Profile it with `SELECT ps_partkey, COUNT(*) FROM samples.tpch.partsupp GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Use it only to join; never sum or average a key. Owner: see org_and_ownership.md.
- `partsupp.ps_suppkey` (key): Supplier; joins supplier.s_suppkey. Profile it with `SELECT ps_suppkey, COUNT(*) FROM samples.tpch.partsupp GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Use it only to join; never sum or average a key. Owner: see org_and_ownership.md.
- `partsupp.ps_availqty` (number): Units available from this supplier. Profile it with `SELECT ps_availqty, COUNT(*) FROM samples.tpch.partsupp GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Whole numbers; safe to sum. Owner: see org_and_ownership.md.
- `partsupp.ps_supplycost` (money or rate): Cost per unit from this supplier. Used in gross margin. Profile it with `SELECT ps_supplycost, COUNT(*) FROM samples.tpch.partsupp GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Aggregate it with SUM or AVG only as a metric definition says; round as rules.md says. Owner: see org_and_ownership.md.
- `partsupp.ps_comment` (code or text): Free text. Profile it with `SELECT ps_comment, COUNT(*) FROM samples.tpch.partsupp GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Compare exact upper-case values; trim is not needed. Owner: see org_and_ownership.md.

Quality notes for `partsupp`: keys are never null; text columns are upper case where they hold codes; comment columns are synthetic text and carry no business meaning. Profile a column with `SELECT col, COUNT(*) FROM samples.tpch.partsupp GROUP BY col ORDER BY 2 DESC LIMIT 20` before relying on its values.

