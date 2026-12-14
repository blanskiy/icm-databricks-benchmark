"""Build the question set: questions.jsonl (question, gold SQL, split, rules used).

Questions come from templates with different parameters. Dev questions are for tuning.
Test questions are for results. Run: python eval/datasets/build_questions.py

Note: TPC-H marks lines returned only up to receipt date 1995-06-17. Questions that use the
"exclude returned lines" rule therefore use fiscal years up to 1996, so the rule really matters.
"""

import argparse
import json
from pathlib import Path

T = "samples.tpch"
NR = "SUM(l.l_extendedprice * (1 - l.l_discount))"
NOT_RET = "l.l_returnflag <> 'R'"
FY = "YEAR(ADD_MONTHS(l.l_shipdate, 11))"
RG = ("CASE WHEN r.r_name = 'AMERICA' THEN 'Americas' "
      "WHEN r.r_name IN ('EUROPE', 'MIDDLE EAST', 'AFRICA') THEN 'EMEA' "
      "WHEN r.r_name = 'ASIA' THEN 'APAC' END")
CUST_GEO = (f"JOIN {T}.orders o ON l.l_orderkey = o.o_orderkey "
            f"JOIN {T}.customer c ON o.o_custkey = c.c_custkey "
            f"JOIN {T}.nation n ON c.c_nationkey = n.n_nationkey "
            f"JOIN {T}.region r ON n.n_regionkey = r.r_regionkey")
PRIORITY = "c.c_acctbal > 5000 AND c.c_mktsegment IN ('BUILDING', 'MACHINERY')"
EXPRESS = "l.l_shipmode IN ('AIR', 'REG AIR')"
PS = f"JOIN {T}.partsupp ps ON l.l_partkey = ps.ps_partkey AND l.l_suppkey = ps.ps_suppkey"
GM = "SUM(l.l_extendedprice * (1 - l.l_discount)) - SUM(ps.ps_supplycost * l.l_quantity)"
GROUPS = {"Americas": "r.r_name = 'AMERICA'",
          "EMEA": "r.r_name IN ('EUROPE', 'MIDDLE EAST', 'AFRICA')",
          "APAC": "r.r_name = 'ASIA'"}


def t_net_rev(y):
    return (f"What was net revenue in fiscal year {y}? Return net_revenue.",
            f"SELECT ROUND({NR}, 2) AS net_revenue FROM {T}.lineitem l "
            f"WHERE {NOT_RET} AND {FY} = {y}",
            ["net_revenue", "fiscal_year"])


def t_gross_rev_cal(y):
    return (f"What was gross revenue in calendar year {y}? Return gross_revenue.",
            f"SELECT ROUND(SUM(l.l_extendedprice), 2) AS gross_revenue FROM {T}.lineitem l "
            f"WHERE YEAR(l.l_shipdate) = {y}",
            ["gross_revenue", "calendar_year"])


def t_rev_by_group(y):
    return (f"Show net revenue by region group for {y}. Return region_group and net_revenue.",
            f"SELECT {RG} AS region_group, ROUND({NR}, 2) AS net_revenue "
            f"FROM {T}.lineitem l {CUST_GEO} WHERE {NOT_RET} AND {FY} = {y} "
            f"GROUP BY 1 ORDER BY 1",
            ["net_revenue", "region_group", "fiscal_year", "customer_region"])


def t_top_nations(y, k):
    return (f"Which {k} nations had the highest net revenue in {y}? Return the nation name and net_revenue.",
            f"SELECT n.n_name, ROUND({NR}, 2) AS net_revenue FROM {T}.lineitem l {CUST_GEO} "
            f"WHERE {NOT_RET} AND {FY} = {y} GROUP BY n.n_nationkey, n.n_name "
            f"ORDER BY net_revenue DESC, n.n_nationkey LIMIT {k}",
            ["net_revenue", "top_n", "fiscal_year", "customer_region"])


def t_ontime_express(y):
    return (f"What was the on-time rate for express shipments in {y}? Return on_time_rate.",
            f"SELECT ROUND(1 - COUNT_IF(l.l_receiptdate > l.l_commitdate) / COUNT(*), 4) "
            f"AS on_time_rate FROM {T}.lineitem l WHERE {EXPRESS} AND {FY} = {y}",
            ["on_time_rate", "express", "fiscal_year"])


def t_aov(y):
    return (f"What was the average order value in {y}? Return aov.",
            f"SELECT ROUND({NR} / COUNT(DISTINCT l.l_orderkey), 2) AS aov "
            f"FROM {T}.lineitem l WHERE {NOT_RET} AND {FY} = {y}",
            ["aov", "net_revenue", "fiscal_year"])


def t_margin(y):
    return (f"What was gross margin in fiscal year {y}? Return gross_margin.",
            f"SELECT ROUND({GM}, 2) AS gross_margin FROM {T}.lineitem l {PS} "
            f"WHERE {NOT_RET} AND {FY} = {y}",
            ["gross_margin", "fiscal_year"])


def t_priority_count_nation(nation):
    return (f"How many priority accounts are in {nation.title()}? Return the count.",
            f"SELECT COUNT(*) AS priority_accounts FROM {T}.customer c "
            f"JOIN {T}.nation n ON c.c_nationkey = n.n_nationkey "
            f"WHERE {PRIORITY} AND n.n_name = '{nation}'",
            ["priority_accounts"])


def t_priority_rev(y):
    return (f"How much net revenue came from priority accounts in {y}? Return net_revenue.",
            f"SELECT ROUND({NR}, 2) AS net_revenue FROM {T}.lineitem l {CUST_GEO} "
            f"WHERE {NOT_RET} AND {PRIORITY} AND {FY} = {y}",
            ["net_revenue", "priority_accounts", "fiscal_year"])


def t_ontime_by_mode(y):
    return (f"Show the on-time rate by ship mode for {y}. Return ship mode and on_time_rate.",
            f"SELECT l.l_shipmode, ROUND(1 - COUNT_IF(l.l_receiptdate > l.l_commitdate) / COUNT(*), 4) "
            f"AS on_time_rate FROM {T}.lineitem l WHERE {FY} = {y} GROUP BY 1 ORDER BY 1",
            ["on_time_rate", "fiscal_year"])


def t_top_suppliers(y, group):
    return (f"Who were the top 3 suppliers by net revenue from {group} customers in {y}? Return supplier name and net_revenue.",
            f"SELECT s.s_name, ROUND({NR}, 2) AS net_revenue FROM {T}.lineitem l {CUST_GEO} "
            f"JOIN {T}.supplier s ON l.l_suppkey = s.s_suppkey "
            f"WHERE {NOT_RET} AND {GROUPS[group]} AND {FY} = {y} "
            f"GROUP BY s.s_suppkey, s.s_name ORDER BY net_revenue DESC, s.s_suppkey LIMIT 3",
            ["net_revenue", "region_group", "top_n", "fiscal_year", "customer_region"])


def t_monthly(y):
    return (f"Show monthly net revenue for fiscal year {y}, by ship month (yyyy-MM). Return month and net_revenue.",
            f"SELECT DATE_FORMAT(l.l_shipdate, 'yyyy-MM') AS month, ROUND({NR}, 2) AS net_revenue "
            f"FROM {T}.lineitem l WHERE {NOT_RET} AND {FY} = {y} GROUP BY 1 ORDER BY 1",
            ["net_revenue", "fiscal_year"])


def t_return_rate(y):
    return (f"What was the return rate in {y}? Return return_rate.",
            f"SELECT ROUND(COUNT_IF(l.l_returnflag = 'R') / COUNT(*), 4) AS return_rate "
            f"FROM {T}.lineitem l WHERE {FY} = {y}",
            ["return_rate", "fiscal_year"])


def t_active_orders():
    return ("How many active orders are there? Return the count.",
            f"SELECT COUNT(DISTINCT o.o_orderkey) AS active_orders FROM {T}.orders o "
            f"WHERE o.o_orderstatus IN ('O', 'P')",
            ["active_orders"])


def t_top_segment(y):
    return (f"Which market segment had the highest net revenue in {y}? Return the segment and net_revenue.",
            f"SELECT c.c_mktsegment, ROUND({NR}, 2) AS net_revenue FROM {T}.lineitem l {CUST_GEO} "
            f"WHERE {NOT_RET} AND {FY} = {y} GROUP BY 1 ORDER BY net_revenue DESC, 1 LIMIT 1",
            ["net_revenue", "top_n", "fiscal_year"])


def t_orders_placed(y):
    return (f"How many orders were placed in calendar year {y}? Return the count.",
            f"SELECT COUNT(DISTINCT o.o_orderkey) AS orders FROM {T}.orders o "
            f"WHERE YEAR(o.o_orderdate) = {y}",
            ["order_count", "calendar_year", "order_date"])


def t_express_vs_std(y):
    return (f"Compare net revenue for express and standard shipping in {y}. Return shipping (express or standard) and net_revenue.",
            f"SELECT CASE WHEN {EXPRESS} THEN 'express' ELSE 'standard' END AS shipping, "
            f"ROUND({NR}, 2) AS net_revenue FROM {T}.lineitem l "
            f"WHERE {NOT_RET} AND {FY} = {y} GROUP BY 1 ORDER BY 1",
            ["net_revenue", "express", "fiscal_year"])


def t_return_by_group(y):
    return (f"Show the return rate by region group for {y}. Return region_group and return_rate.",
            f"SELECT {RG} AS region_group, ROUND(COUNT_IF(l.l_returnflag = 'R') / COUNT(*), 4) "
            f"AS return_rate FROM {T}.lineitem l {CUST_GEO} WHERE {FY} = {y} GROUP BY 1 ORDER BY 1",
            ["return_rate", "region_group", "fiscal_year", "customer_region"])


def t_top_brands_margin(y, k):
    return (f"Which {k} brands had the highest gross margin in {y}? Return brand and gross_margin.",
            f"SELECT p.p_brand, ROUND({GM}, 2) AS gross_margin FROM {T}.lineitem l {PS} "
            f"JOIN {T}.part p ON l.l_partkey = p.p_partkey WHERE {NOT_RET} AND {FY} = {y} "
            f"GROUP BY 1 ORDER BY gross_margin DESC, 1 LIMIT {k}",
            ["gross_margin", "top_n", "fiscal_year"])


def t_ontime_group_cal(y):
    return (f"Show the on-time rate by region group for calendar year {y}. Return region_group and on_time_rate.",
            f"SELECT {RG} AS region_group, ROUND(1 - COUNT_IF(l.l_receiptdate > l.l_commitdate) / COUNT(*), 4) "
            f"AS on_time_rate FROM {T}.lineitem l {CUST_GEO} WHERE YEAR(l.l_shipdate) = {y} "
            f"GROUP BY 1 ORDER BY 1",
            ["on_time_rate", "region_group", "calendar_year", "customer_region"])


def dev_items():
    return [
    t_net_rev(1993), t_gross_rev_cal(1993), t_rev_by_group(1993), t_top_nations(1993, 5),
    t_ontime_express(1993), t_aov(1993), t_margin(1993), t_priority_count_nation("GERMANY"),
    t_priority_rev(1993), t_top_suppliers(1993, "Americas"), t_monthly(1993), t_return_rate(1993),
    t_top_segment(1993), t_orders_placed(1993), t_express_vs_std(1993),
]

def test_items():
    return [
    t_net_rev(1995), t_net_rev(1994), t_gross_rev_cal(1995), t_gross_rev_cal(1997),
    t_rev_by_group(1995), t_rev_by_group(1994), t_top_nations(1995, 5), t_top_nations(1994, 3),
    t_ontime_express(1995), t_ontime_express(1997), t_aov(1995), t_aov(1994),
    t_margin(1995), t_margin(1996), t_priority_count_nation("BRAZIL"),
    t_priority_count_nation("JAPAN"), t_priority_rev(1995), t_priority_rev(1994),
    t_ontime_by_mode(1995), t_ontime_by_mode(1997), t_top_suppliers(1995, "EMEA"),
    t_top_suppliers(1996, "APAC"), t_monthly(1996), t_return_rate(1995), t_return_rate(1994),
    t_active_orders(), t_top_segment(1995), t_top_segment(1994), t_orders_placed(1995),
    t_orders_placed(1997), t_express_vs_std(1995), t_express_vs_std(1996),
    t_return_by_group(1995), t_return_by_group(1996), t_top_brands_margin(1995, 5),
    t_top_brands_margin(1994, 3), t_ontime_group_cal(1995), t_ontime_group_cal(1996),
    t_rev_by_group(1996), t_ontime_by_mode(1996),
]


def main():
    """Defaults reproduce the locked question set. H5 change tests override the two rules:
    --fy-offset 10 (fiscal year starts 1 Mar), --priority-min 7500, --out <other file>."""
    global FY, PRIORITY
    ap = argparse.ArgumentParser()
    ap.add_argument("--fy-offset", type=int, default=11)
    ap.add_argument("--priority-min", type=int, default=5000)
    ap.add_argument("--out", default=str(Path(__file__).with_name("questions.jsonl")))
    a = ap.parse_args()
    FY = f"YEAR(ADD_MONTHS(l.l_shipdate, {a.fy_offset}))"
    PRIORITY = f"c.c_acctbal > {a.priority_min} AND c.c_mktsegment IN ('BUILDING', 'MACHINERY')"
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    rows = []
    for split, items in (("dev", dev_items()), ("test", test_items())):
        for i, (q, sql, rules) in enumerate(items, 1):
            rows.append({"id": f"{split}-{i:02d}", "split": split, "question": q,
                         "gold_sql": sql, "rules": rules})
    out.write_text("\n".join(json.dumps(r) for r in rows) + "\n", encoding="utf-8")
    print(f"{len(rows)} questions -> {out}")


if __name__ == "__main__":
    main()
