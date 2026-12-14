CREATE OR REPLACE VIEW icm_bench.dev_blanskiy_bench.g3_orders_metrics
WITH METRICS
LANGUAGE YAML
AS $$
version: '1.1'
source: samples.tpch.orders
comment: 'ICM benchmark G3: metrics on orders. Grain: One order. Key: o_orderkey. Generated from icm/reference.'
joins:
- name: dim_customer
  source: samples.tpch.customer
  'on': source.o_custkey = dim_customer.c_custkey
  joins:
  - name: dim_nation
    source: samples.tpch.nation
    'on': dim_customer.c_nationkey = dim_nation.n_nationkey
    joins:
    - name: dim_region
      source: samples.tpch.region
      'on': dim_nation.n_regionkey = dim_region.r_regionkey
dimensions:
- name: o_orderkey
  expr: source.o_orderkey
  comment: 'orders.o_orderkey. Grain: One order. Key: o_orderkey.'
- name: o_custkey
  expr: source.o_custkey
  comment: 'orders.o_custkey. Grain: One order. Key: o_orderkey.'
- name: o_orderstatus
  expr: source.o_orderstatus
  comment: 'orders.o_orderstatus. Grain: One order. Key: o_orderkey.'
- name: o_totalprice
  expr: source.o_totalprice
  comment: 'orders.o_totalprice. Grain: One order. Key: o_orderkey.'
- name: o_orderdate
  expr: source.o_orderdate
  comment: 'orders.o_orderdate. Grain: One order. Key: o_orderkey.'
- name: o_orderpriority
  expr: source.o_orderpriority
  comment: 'orders.o_orderpriority. Grain: One order. Key: o_orderkey.'
- name: c_custkey
  expr: dim_customer.c_custkey
  comment: 'customer.c_custkey. Grain: One customer. Key: c_custkey. Reached through the order''s customer: a sale''s region is the customer''s region.'
- name: c_name
  expr: dim_customer.c_name
  comment: 'customer.c_name. Grain: One customer. Key: c_custkey. Reached through the order''s customer: a sale''s region is the customer''s region.'
- name: c_nationkey
  expr: dim_customer.c_nationkey
  comment: 'customer.c_nationkey. Grain: One customer. Key: c_custkey. Reached through the order''s customer: a sale''s region is the customer''s region.'
- name: c_acctbal
  expr: dim_customer.c_acctbal
  comment: 'customer.c_acctbal. Grain: One customer. Key: c_custkey. Reached through the order''s customer: a sale''s region is the customer''s region.'
- name: c_mktsegment
  expr: dim_customer.c_mktsegment
  comment: 'customer.c_mktsegment. Grain: One customer. Key: c_custkey. Reached through the order''s customer: a sale''s region is the customer''s region.'
- name: n_nationkey
  expr: dim_customer.dim_nation.n_nationkey
  comment: 'nation.n_nationkey. Grain: One country. Key: n_nationkey. Reached through the order''s customer: a sale''s region is the customer''s region.'
- name: n_name
  expr: dim_customer.dim_nation.n_name
  comment: 'nation.n_name. Grain: One country. Key: n_nationkey. Reached through the order''s customer: a sale''s region is the customer''s region.'
- name: n_regionkey
  expr: dim_customer.dim_nation.n_regionkey
  comment: 'nation.n_regionkey. Grain: One country. Key: n_nationkey. Reached through the order''s customer: a sale''s region is the customer''s region.'
- name: r_regionkey
  expr: dim_customer.dim_nation.dim_region.r_regionkey
  comment: 'region.r_regionkey. Grain: One region. Key: r_regionkey. Reached through the order''s customer: a sale''s region is the customer''s region.'
- name: r_name
  expr: dim_customer.dim_nation.dim_region.r_name
  comment: 'region.r_name. Grain: One region. Key: r_regionkey. Reached through the order''s customer: a sale''s region is the customer''s region.'
- name: region_group
  expr: CASE WHEN dim_customer.dim_nation.dim_region.r_name IN ('AMERICA') THEN 'Americas' WHEN dim_customer.dim_nation.dim_region.r_name IN ('EUROPE', 'MIDDLE EAST', 'AFRICA') THEN 'EMEA' WHEN dim_customer.dim_nation.dim_region.r_name IN ('ASIA') THEN 'APAC' END
  comment: Region group of the customer's region (Americas, EMEA, APAC).
- name: priority_account
  expr: dim_customer.c_acctbal > 5000 AND dim_customer.c_mktsegment IN ('BUILDING', 'MACHINERY')
  comment: customers with `c_acctbal > 5000` in segment `BUILDING` or `MACHINERY`.
measures:
- name: Order count
  expr: COUNT(DISTINCT source.o_orderkey)
  comment: Distinct orders
  synonyms:
  - order count
- name: Active orders
  expr: COUNT(DISTINCT source.o_orderkey) FILTER (WHERE source.o_orderstatus IN ('O', 'P'))
  comment: Orders not yet fully shipped
  synonyms:
  - active orders
  - active orders
$$
