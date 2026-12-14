# Data dictionary

Every column of the listed samples.tpch tables: type, meaning and typical values. Grain and joins are in schema.md. Locked definitions (net revenue, gross revenue, gross margin, order count, active orders, AOV, late line, on-time rate, return rate, fiscal year, region groups, priority accounts, express shipping, output rules) live in metrics.md and rules.md. Nothing in this file changes them; where a KPI here builds on one of them, use the metrics.md definition as written.

## customer

One customer account.

| Column | Type | Meaning | Typical values |
| --- | --- | --- | --- |
| `c_custkey` | BIGINT | Customer key; primary key. | 1-150,000 |
| `c_name` | STRING | Customer name. | Customer#000000001 ... |
| `c_address` | STRING | Street address (synthetic). | random text |
| `c_nationkey` | BIGINT | Customer's nation; joins nation.n_nationkey. Decides a sale's region. | 0-24 |
| `c_phone` | STRING | Phone number; the first two digits are the nation key plus 10. | 11-xxx-xxx-xxxx |
| `c_acctbal` | DECIMAL(18,2) | Account balance in reporting currency. | -999.99 to 9,999.99 |
| `c_mktsegment` | STRING | Market segment. | AUTOMOBILE, BUILDING, FURNITURE, HOUSEHOLD, MACHINERY |
| `c_comment` | STRING | Free text. | random words |

### Usage notes for `customer`

- `customer.c_custkey` (key): Customer key; primary key. Profile it with `SELECT c_custkey, COUNT(*) FROM samples.tpch.customer GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Use it only to join; never sum or average a key. Owner: see org_and_ownership.md.
- `customer.c_name` (code or text): Customer name. Profile it with `SELECT c_name, COUNT(*) FROM samples.tpch.customer GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Compare exact upper-case values; trim is not needed. Owner: see org_and_ownership.md.
- `customer.c_address` (code or text): Street address (synthetic). Profile it with `SELECT c_address, COUNT(*) FROM samples.tpch.customer GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Compare exact upper-case values; trim is not needed. Owner: see org_and_ownership.md.
- `customer.c_nationkey` (key): Customer's nation; joins nation.n_nationkey. Decides a sale's region. Profile it with `SELECT c_nationkey, COUNT(*) FROM samples.tpch.customer GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Use it only to join; never sum or average a key. Owner: see org_and_ownership.md.
- `customer.c_phone` (code or text): Phone number; the first two digits are the nation key plus 10. Profile it with `SELECT c_phone, COUNT(*) FROM samples.tpch.customer GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Compare exact upper-case values; trim is not needed. Owner: see org_and_ownership.md.
- `customer.c_acctbal` (money or rate): Account balance in reporting currency. Profile it with `SELECT c_acctbal, COUNT(*) FROM samples.tpch.customer GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Aggregate it with SUM or AVG only as a metric definition says; round as rules.md says. Owner: see org_and_ownership.md.
- `customer.c_mktsegment` (code or text): Market segment. Profile it with `SELECT c_mktsegment, COUNT(*) FROM samples.tpch.customer GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Compare exact upper-case values; trim is not needed. Owner: see org_and_ownership.md.
- `customer.c_comment` (code or text): Free text. Profile it with `SELECT c_comment, COUNT(*) FROM samples.tpch.customer GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Compare exact upper-case values; trim is not needed. Owner: see org_and_ownership.md.

Quality notes for `customer`: keys are never null; text columns are upper case where they hold codes; comment columns are synthetic text and carry no business meaning. Profile a column with `SELECT col, COUNT(*) FROM samples.tpch.customer GROUP BY col ORDER BY 2 DESC LIMIT 20` before relying on its values.

## supplier

One supplier.

| Column | Type | Meaning | Typical values |
| --- | --- | --- | --- |
| `s_suppkey` | BIGINT | Supplier key; primary key. | 1-10,000 |
| `s_name` | STRING | Supplier name. | Supplier#000000001 ... |
| `s_address` | STRING | Street address (synthetic). | random text |
| `s_nationkey` | BIGINT | Supplier's nation; joins nation.n_nationkey. | 0-24 |
| `s_phone` | STRING | Phone number. | xx-xxx-xxx-xxxx |
| `s_acctbal` | DECIMAL(18,2) | Supplier account balance. | -999.99 to 9,999.99 |
| `s_comment` | STRING | Free text; a few rows mention customer complaints. | random words |

### Usage notes for `supplier`

- `supplier.s_suppkey` (key): Supplier key; primary key. Profile it with `SELECT s_suppkey, COUNT(*) FROM samples.tpch.supplier GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Use it only to join; never sum or average a key. Owner: see org_and_ownership.md.
- `supplier.s_name` (code or text): Supplier name. Profile it with `SELECT s_name, COUNT(*) FROM samples.tpch.supplier GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Compare exact upper-case values; trim is not needed. Owner: see org_and_ownership.md.
- `supplier.s_address` (code or text): Street address (synthetic). Profile it with `SELECT s_address, COUNT(*) FROM samples.tpch.supplier GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Compare exact upper-case values; trim is not needed. Owner: see org_and_ownership.md.
- `supplier.s_nationkey` (key): Supplier's nation; joins nation.n_nationkey. Profile it with `SELECT s_nationkey, COUNT(*) FROM samples.tpch.supplier GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Use it only to join; never sum or average a key. Owner: see org_and_ownership.md.
- `supplier.s_phone` (code or text): Phone number. Profile it with `SELECT s_phone, COUNT(*) FROM samples.tpch.supplier GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Compare exact upper-case values; trim is not needed. Owner: see org_and_ownership.md.
- `supplier.s_acctbal` (money or rate): Supplier account balance. Profile it with `SELECT s_acctbal, COUNT(*) FROM samples.tpch.supplier GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Aggregate it with SUM or AVG only as a metric definition says; round as rules.md says. Owner: see org_and_ownership.md.
- `supplier.s_comment` (code or text): Free text; a few rows mention customer complaints. Profile it with `SELECT s_comment, COUNT(*) FROM samples.tpch.supplier GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Compare exact upper-case values; trim is not needed. Owner: see org_and_ownership.md.

Quality notes for `supplier`: keys are never null; text columns are upper case where they hold codes; comment columns are synthetic text and carry no business meaning. Profile a column with `SELECT col, COUNT(*) FROM samples.tpch.supplier GROUP BY col ORDER BY 2 DESC LIMIT 20` before relying on its values.

## nation

One of 25 nations.

| Column | Type | Meaning | Typical values |
| --- | --- | --- | --- |
| `n_nationkey` | BIGINT | Nation key; primary key. | 0-24 |
| `n_name` | STRING | Nation name, upper case. | ALGERIA, ARGENTINA, BRAZIL ... UNITED STATES |
| `n_regionkey` | BIGINT | Region; joins region.r_regionkey. | 0-4 |
| `n_comment` | STRING | Free text. | random words |

### Usage notes for `nation`

- `nation.n_nationkey` (key): Nation key; primary key. Profile it with `SELECT n_nationkey, COUNT(*) FROM samples.tpch.nation GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Use it only to join; never sum or average a key. Owner: see org_and_ownership.md.
- `nation.n_name` (code or text): Nation name, upper case. Profile it with `SELECT n_name, COUNT(*) FROM samples.tpch.nation GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Compare exact upper-case values; trim is not needed. Owner: see org_and_ownership.md.
- `nation.n_regionkey` (key): Region; joins region.r_regionkey. Profile it with `SELECT n_regionkey, COUNT(*) FROM samples.tpch.nation GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Use it only to join; never sum or average a key. Owner: see org_and_ownership.md.
- `nation.n_comment` (code or text): Free text. Profile it with `SELECT n_comment, COUNT(*) FROM samples.tpch.nation GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Compare exact upper-case values; trim is not needed. Owner: see org_and_ownership.md.

Quality notes for `nation`: keys are never null; text columns are upper case where they hold codes; comment columns are synthetic text and carry no business meaning. Profile a column with `SELECT col, COUNT(*) FROM samples.tpch.nation GROUP BY col ORDER BY 2 DESC LIMIT 20` before relying on its values.

## region

One of 5 regions.

| Column | Type | Meaning | Typical values |
| --- | --- | --- | --- |
| `r_regionkey` | BIGINT | Region key; primary key. | 0-4 |
| `r_name` | STRING | Region name, upper case. Region groups are defined in rules.md. | AFRICA, AMERICA, ASIA, EUROPE, MIDDLE EAST |
| `r_comment` | STRING | Free text. | random words |

### Usage notes for `region`

- `region.r_regionkey` (key): Region key; primary key. Profile it with `SELECT r_regionkey, COUNT(*) FROM samples.tpch.region GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Use it only to join; never sum or average a key. Owner: see org_and_ownership.md.
- `region.r_name` (code or text): Region name, upper case. Region groups are defined in rules.md. Profile it with `SELECT r_name, COUNT(*) FROM samples.tpch.region GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Compare exact upper-case values; trim is not needed. Owner: see org_and_ownership.md.
- `region.r_comment` (code or text): Free text. Profile it with `SELECT r_comment, COUNT(*) FROM samples.tpch.region GROUP BY 1 ORDER BY 2 DESC LIMIT 20`. Compare exact upper-case values; trim is not needed. Owner: see org_and_ownership.md.

Quality notes for `region`: keys are never null; text columns are upper case where they hold codes; comment columns are synthetic text and carry no business meaning. Profile a column with `SELECT col, COUNT(*) FROM samples.tpch.region GROUP BY col ORDER BY 2 DESC LIMIT 20` before relying on its values.

