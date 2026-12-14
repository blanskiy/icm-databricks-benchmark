CREATE OR REPLACE VIEW icm_bench.dev_blanskiy_bench.g3_customer_metrics
WITH METRICS
LANGUAGE YAML
AS $$
version: '1.1'
source: samples.tpch.customer
comment: 'ICM benchmark G3: metrics on customer. Grain: One customer. Key: c_custkey. Generated from icm/reference.'
joins:
- name: dim_nation
  source: samples.tpch.nation
  'on': source.c_nationkey = dim_nation.n_nationkey
  joins:
  - name: dim_region
    source: samples.tpch.region
    'on': dim_nation.n_regionkey = dim_region.r_regionkey
dimensions:
- name: c_custkey
  expr: source.c_custkey
  comment: 'customer.c_custkey. Grain: One customer. Key: c_custkey.'
- name: c_name
  expr: source.c_name
  comment: 'customer.c_name. Grain: One customer. Key: c_custkey.'
- name: c_nationkey
  expr: source.c_nationkey
  comment: 'customer.c_nationkey. Grain: One customer. Key: c_custkey.'
- name: c_acctbal
  expr: source.c_acctbal
  comment: 'customer.c_acctbal. Grain: One customer. Key: c_custkey.'
- name: c_mktsegment
  expr: source.c_mktsegment
  comment: 'customer.c_mktsegment. Grain: One customer. Key: c_custkey.'
- name: n_nationkey
  expr: dim_nation.n_nationkey
  comment: 'nation.n_nationkey. Grain: One country. Key: n_nationkey.'
- name: n_name
  expr: dim_nation.n_name
  comment: 'nation.n_name. Grain: One country. Key: n_nationkey.'
- name: n_regionkey
  expr: dim_nation.n_regionkey
  comment: 'nation.n_regionkey. Grain: One country. Key: n_nationkey.'
- name: r_regionkey
  expr: dim_nation.dim_region.r_regionkey
  comment: 'region.r_regionkey. Grain: One region. Key: r_regionkey.'
- name: r_name
  expr: dim_nation.dim_region.r_name
  comment: 'region.r_name. Grain: One region. Key: r_regionkey.'
- name: region_group
  expr: CASE WHEN dim_nation.dim_region.r_name IN ('AMERICA') THEN 'Americas' WHEN dim_nation.dim_region.r_name IN ('EUROPE', 'MIDDLE EAST', 'AFRICA') THEN 'EMEA' WHEN dim_nation.dim_region.r_name IN ('ASIA') THEN 'APAC' END
  comment: Region group of the customer's region (Americas, EMEA, APAC).
- name: priority_account
  expr: source.c_acctbal > 5000 AND source.c_mktsegment IN ('BUILDING', 'MACHINERY')
  comment: customers with `c_acctbal > 5000` in segment `BUILDING` or `MACHINERY`.
measures:
- name: Customer count
  expr: COUNT(DISTINCT source.c_custkey)
  comment: 'Number of distinct customer rows (Grain: One customer. Key: c_custkey.)'
  synonyms:
  - number of customers
  - customers
$$
