CREATE OR REPLACE VIEW icm_bench.dev_blanskiy_bench.g3_lineitem_metrics
WITH METRICS
LANGUAGE YAML
AS $$
version: '1.1'
source: samples.tpch.lineitem
comment: 'ICM benchmark G3: metrics on lineitem. Grain: One line of an order. Key: l_orderkey, l_linenumber. Generated from icm/reference.'
joins:
- name: dim_orders
  source: samples.tpch.orders
  'on': source.l_orderkey = dim_orders.o_orderkey
  joins:
  - name: dim_customer
    source: samples.tpch.customer
    'on': dim_orders.o_custkey = dim_customer.c_custkey
    joins:
    - name: dim_nation
      source: samples.tpch.nation
      'on': dim_customer.c_nationkey = dim_nation.n_nationkey
      joins:
      - name: dim_region
        source: samples.tpch.region
        'on': dim_nation.n_regionkey = dim_region.r_regionkey
- name: dim_supplier
  source: samples.tpch.supplier
  'on': source.l_suppkey = dim_supplier.s_suppkey
- name: dim_partsupp
  source: samples.tpch.partsupp
  'on': source.l_partkey = dim_partsupp.ps_partkey AND source.l_suppkey = dim_partsupp.ps_suppkey
- name: dim_part
  source: samples.tpch.part
  'on': source.l_partkey = dim_part.p_partkey
dimensions:
- name: l_orderkey
  expr: source.l_orderkey
  comment: 'lineitem.l_orderkey. Grain: One line of an order. Key: l_orderkey, l_linenumber.'
- name: l_linenumber
  expr: source.l_linenumber
  comment: 'lineitem.l_linenumber. Grain: One line of an order. Key: l_orderkey, l_linenumber.'
- name: l_partkey
  expr: source.l_partkey
  comment: 'lineitem.l_partkey. Grain: One line of an order. Key: l_orderkey, l_linenumber.'
- name: l_suppkey
  expr: source.l_suppkey
  comment: 'lineitem.l_suppkey. Grain: One line of an order. Key: l_orderkey, l_linenumber.'
- name: l_shipdate
  expr: source.l_shipdate
  comment: 'lineitem.l_shipdate. Grain: One line of an order. Key: l_orderkey, l_linenumber.'
- name: l_commitdate
  expr: source.l_commitdate
  comment: 'lineitem.l_commitdate. Grain: One line of an order. Key: l_orderkey, l_linenumber.'
- name: l_receiptdate
  expr: source.l_receiptdate
  comment: 'lineitem.l_receiptdate. Grain: One line of an order. Key: l_orderkey, l_linenumber.'
- name: l_shipmode
  expr: source.l_shipmode
  comment: 'lineitem.l_shipmode. Grain: One line of an order. Key: l_orderkey, l_linenumber.'
- name: o_orderkey
  expr: dim_orders.o_orderkey
  comment: 'orders.o_orderkey. Grain: One order. Key: o_orderkey.'
- name: o_custkey
  expr: dim_orders.o_custkey
  comment: 'orders.o_custkey. Grain: One order. Key: o_orderkey.'
- name: o_orderstatus
  expr: dim_orders.o_orderstatus
  comment: 'orders.o_orderstatus. Grain: One order. Key: o_orderkey.'
- name: o_totalprice
  expr: dim_orders.o_totalprice
  comment: 'orders.o_totalprice. Grain: One order. Key: o_orderkey.'
- name: o_orderdate
  expr: dim_orders.o_orderdate
  comment: 'orders.o_orderdate. Grain: One order. Key: o_orderkey.'
- name: o_orderpriority
  expr: dim_orders.o_orderpriority
  comment: 'orders.o_orderpriority. Grain: One order. Key: o_orderkey.'
- name: c_custkey
  expr: dim_orders.dim_customer.c_custkey
  comment: 'customer.c_custkey. Grain: One customer. Key: c_custkey. Reached through the order''s customer: a sale''s region is the customer''s region.'
- name: c_name
  expr: dim_orders.dim_customer.c_name
  comment: 'customer.c_name. Grain: One customer. Key: c_custkey. Reached through the order''s customer: a sale''s region is the customer''s region.'
- name: c_nationkey
  expr: dim_orders.dim_customer.c_nationkey
  comment: 'customer.c_nationkey. Grain: One customer. Key: c_custkey. Reached through the order''s customer: a sale''s region is the customer''s region.'
- name: c_acctbal
  expr: dim_orders.dim_customer.c_acctbal
  comment: 'customer.c_acctbal. Grain: One customer. Key: c_custkey. Reached through the order''s customer: a sale''s region is the customer''s region.'
- name: c_mktsegment
  expr: dim_orders.dim_customer.c_mktsegment
  comment: 'customer.c_mktsegment. Grain: One customer. Key: c_custkey. Reached through the order''s customer: a sale''s region is the customer''s region.'
- name: n_nationkey
  expr: dim_orders.dim_customer.dim_nation.n_nationkey
  comment: 'nation.n_nationkey. Grain: One country. Key: n_nationkey. Reached through the order''s customer: a sale''s region is the customer''s region.'
- name: n_name
  expr: dim_orders.dim_customer.dim_nation.n_name
  comment: 'nation.n_name. Grain: One country. Key: n_nationkey. Reached through the order''s customer: a sale''s region is the customer''s region.'
- name: n_regionkey
  expr: dim_orders.dim_customer.dim_nation.n_regionkey
  comment: 'nation.n_regionkey. Grain: One country. Key: n_nationkey. Reached through the order''s customer: a sale''s region is the customer''s region.'
- name: r_regionkey
  expr: dim_orders.dim_customer.dim_nation.dim_region.r_regionkey
  comment: 'region.r_regionkey. Grain: One region. Key: r_regionkey. Reached through the order''s customer: a sale''s region is the customer''s region.'
- name: r_name
  expr: dim_orders.dim_customer.dim_nation.dim_region.r_name
  comment: 'region.r_name. Grain: One region. Key: r_regionkey. Reached through the order''s customer: a sale''s region is the customer''s region.'
- name: s_suppkey
  expr: dim_supplier.s_suppkey
  comment: 'supplier.s_suppkey. Grain: One supplier. Key: s_suppkey.'
- name: s_name
  expr: dim_supplier.s_name
  comment: 'supplier.s_name. Grain: One supplier. Key: s_suppkey.'
- name: s_nationkey
  expr: dim_supplier.s_nationkey
  comment: 'supplier.s_nationkey. Grain: One supplier. Key: s_suppkey.'
- name: ps_partkey
  expr: dim_partsupp.ps_partkey
  comment: 'partsupp.ps_partkey. Grain: One part from one supplier. Key: ps_partkey, ps_suppkey.'
- name: ps_suppkey
  expr: dim_partsupp.ps_suppkey
  comment: 'partsupp.ps_suppkey. Grain: One part from one supplier. Key: ps_partkey, ps_suppkey.'
- name: ps_availqty
  expr: dim_partsupp.ps_availqty
  comment: 'partsupp.ps_availqty. Grain: One part from one supplier. Key: ps_partkey, ps_suppkey.'
- name: p_partkey
  expr: dim_part.p_partkey
  comment: 'part.p_partkey. Grain: One part. Key: p_partkey.'
- name: p_name
  expr: dim_part.p_name
  comment: 'part.p_name. Grain: One part. Key: p_partkey.'
- name: p_brand
  expr: dim_part.p_brand
  comment: 'part.p_brand. Grain: One part. Key: p_partkey.'
- name: p_type
  expr: dim_part.p_type
  comment: 'part.p_type. Grain: One part. Key: p_partkey.'
- name: p_size
  expr: dim_part.p_size
  comment: 'part.p_size. Grain: One part. Key: p_partkey.'
- name: fiscal_year
  expr: YEAR(ADD_MONTHS(source.l_shipdate, 11))
  comment: Fiscal year N runs 1 Feb of N-1 to 31 Jan of N. 'Year' means fiscal year unless the question says calendar year.
- name: region_group
  expr: CASE WHEN dim_orders.dim_customer.dim_nation.dim_region.r_name IN ('AMERICA') THEN 'Americas' WHEN dim_orders.dim_customer.dim_nation.dim_region.r_name IN ('EUROPE', 'MIDDLE EAST', 'AFRICA') THEN 'EMEA' WHEN dim_orders.dim_customer.dim_nation.dim_region.r_name IN ('ASIA') THEN 'APAC' END
  comment: Region group of the customer's region (Americas, EMEA, APAC).
- name: shipping_class
  expr: CASE WHEN source.l_shipmode IN ('AIR', 'REG AIR') THEN 'express' ELSE 'standard' END
  comment: express or standard shipping.
- name: priority_account
  expr: dim_orders.dim_customer.c_acctbal > 5000 AND dim_orders.dim_customer.c_mktsegment IN ('BUILDING', 'MACHINERY')
  comment: customers with `c_acctbal > 5000` in segment `BUILDING` or `MACHINERY`.
measures:
- name: Net revenue
  expr: SUM(CASE WHEN source.l_returnflag <> 'R' THEN source.l_extendedprice * (1 - source.l_discount) END)
  comment: Money kept after discount, returned lines excluded
  synonyms:
  - net revenue
- name: Gross revenue
  expr: SUM(source.l_extendedprice)
  comment: List price before discount, returned lines included
  synonyms:
  - gross revenue
- name: Gross margin
  expr: (SUM(CASE WHEN source.l_returnflag <> 'R' THEN source.l_extendedprice * (1 - source.l_discount) END)) - SUM(CASE WHEN source.l_returnflag <> 'R' THEN dim_partsupp.ps_supplycost * source.l_quantity END)
  comment: Net revenue minus supply cost of what was sold
  synonyms:
  - gross margin
- name: Average order value (AOV)
  expr: (SUM(CASE WHEN source.l_returnflag <> 'R' THEN source.l_extendedprice * (1 - source.l_discount) END)) / COUNT(DISTINCT CASE WHEN source.l_returnflag <> 'R' THEN source.l_orderkey END)
  comment: Net revenue per order
  synonyms:
  - aov
  - average order value
  - average order value (aov)
- name: On-time rate
  expr: 1 - COUNT_IF(source.l_receiptdate > source.l_commitdate) / COUNT(*)
  comment: Share of lines not late
  synonyms:
  - on-time rate
- name: Return rate
  expr: COUNT_IF(source.l_returnflag = 'R') / COUNT(*)
  comment: Share of lines returned
  synonyms:
  - return rate
- name: Late lines
  expr: COUNT(1) FILTER (WHERE source.l_receiptdate > source.l_commitdate)
  comment: Line received after the date promised
  synonyms:
  - late lines
  - late line
$$
