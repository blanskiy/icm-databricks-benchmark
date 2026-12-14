# Data lineage and pipelines

How each table is loaded. Locked definitions (net revenue, gross revenue, gross margin, order count, active orders, AOV, late line, on-time rate, return rate, fiscal year, region groups, priority accounts, express shipping, output rules) live in metrics.md and rules.md. Nothing in this file changes them; where a KPI here builds on one of them, use the metrics.md definition as written.

## orders_ingest

- **Source:** ERP order export (nightly file).
- **Target:** orders, lineitem.
- **Schedule:** daily 01:00. **Owner:** Data engineering.
- **Steps:**
  1. land the file in the raw volume
  2. validate row counts against the control file
  3. deduplicate on o_orderkey and (l_orderkey, l_linenumber)
  4. run the block-load quality checks
  5. publish by swapping the table version
- **On failure:** the previous published version stays live; the owner is paged.

## customer_master

- **Source:** CRM customer extract.
- **Target:** customer.
- **Schedule:** daily 02:00. **Owner:** Sales operations.
- **Steps:**
  1. land the extract
  2. standardize segment codes to upper case
  3. mask address and phone in the analyst view
  4. run key and domain checks
  5. publish
- **On failure:** the previous published version stays live; the owner is paged.

## supplier_master

- **Source:** Procurement system.
- **Target:** supplier, partsupp.
- **Schedule:** daily 02:30. **Owner:** Procurement.
- **Steps:**
  1. land the extract
  2. check every partsupp pair has a supplier and a part
  3. publish
- **On failure:** the previous published version stays live; the owner is paged.

## product_catalog

- **Source:** PIM catalog export.
- **Target:** part.
- **Schedule:** weekly Sunday 03:00. **Owner:** Product management.
- **Steps:**
  1. land the export
  2. validate brand belongs to manufacturer
  3. publish
- **On failure:** the previous published version stays live; the owner is paged.

## geography

- **Source:** Static reference file.
- **Target:** nation, region.
- **Schedule:** on change only. **Owner:** Data platform.
- **Steps:**
  1. review by data owner
  2. load
  3. publish
- **On failure:** the previous published version stays live; the owner is paged.

## returns_feed

- **Source:** Warehouse returns system.
- **Target:** lineitem.l_returnflag.
- **Schedule:** daily 01:30. **Owner:** Quality.
- **Steps:**
  1. match returns to lines
  2. set R or A
  3. lines not yet decided keep N
- **On failure:** the previous published version stays live; the owner is paged.

