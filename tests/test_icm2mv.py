"""Offline tests for toolkit/icm2mv: parse the example rules and check the generated views."""

import importlib.util
import shutil
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
TOOL = ROOT / "toolkit" / "icm2mv"
EXAMPLE = TOOL / "example" / "semantic"

spec = importlib.util.spec_from_file_location("icm2mv", TOOL / "icm2mv.py")
icm2mv = importlib.util.module_from_spec(spec)
sys.modules["icm2mv"] = icm2mv
spec.loader.exec_module(icm2mv)


@pytest.fixture(scope="module")
def sem():
    return icm2mv.parse(EXAMPLE)


@pytest.fixture(scope="module")
def views(sem):
    return icm2mv.build(sem)


def test_example_parses_clean(sem):
    assert sem.errors == []
    assert sem.source_schema == "samples.tpch"
    assert len(sem.metrics) == 10 and len(sem.dimensions) == 4 and sem.instructions


def test_one_view_per_grain_table(views):
    assert sorted(views) == ["customer_metrics", "lineitem_metrics", "orders_metrics"]


def test_region_comes_through_the_customer(views):
    li = views["lineitem_metrics"]
    rg = next(d for d in li["dimensions"] if d["name"] == "region_group")
    assert "dim_orders.dim_customer.dim_nation.dim_region.r_name" in rg["expr"]
    top = [j["name"] for j in li["joins"]]
    assert top == ["dim_orders", "dim_supplier", "dim_partsupp", "dim_part"]
    nested = li["joins"][0]["joins"][0]
    assert nested["name"] == "dim_customer"
    assert nested["on"] == "dim_orders.o_custkey = dim_customer.c_custkey"


def test_dimension_only_where_reachable(views):
    names = {v: {d["name"] for d in s["dimensions"]} for v, s in views.items()}
    assert "fiscal_year" in names["lineitem_metrics"]
    assert "fiscal_year" not in names["orders_metrics"]
    assert "priority_account" in names["customer_metrics"]
    assert "shipping_class" not in names["customer_metrics"]


def test_measures_use_view_paths(views):
    m = {x["name"]: x for x in views["lineitem_metrics"]["measures"]}
    assert "source.l_extendedprice" in m["Net revenue"]["expr"]
    assert "dim_partsupp.ps_supplycost" in m["Gross margin"]["expr"]
    assert "aov" in m["Average order value"]["synonyms"]


def test_ddl_and_genie_space(sem, views):
    sql = icm2mv.ddl("main.sem", "lineitem_metrics", views["lineitem_metrics"])
    assert sql.startswith("CREATE OR REPLACE VIEW main.sem.lineitem_metrics\nWITH METRICS")
    space = icm2mv.genie_space(sem, "main.sem", views)
    ids = [t["identifier"] for t in space["data_sources"]["tables"]]
    assert ids == sorted(ids) and len(ids) == 3
    assert "fiscal_year" in space["instructions"]["text_instructions"][0]["content"][0]


def test_problems_are_reported(tmp_path):
    bad = tmp_path / "semantic"
    shutil.copytree(EXAMPLE, bad)
    m = (bad / "metrics.md").read_text()
    m += "| Bad one | warehouse | `SUM(warehouse.x)` | nope | |\n"
    m += "| Supplier spend | supplier | `SUM(lineitem.l_extendedprice)` | unreachable | |\n"
    (bad / "metrics.md").write_text(m)
    errs = icm2mv.parse(bad).errors
    assert any("unknown table 'warehouse'" in e for e in errs)
    assert any("cannot reach ['lineitem']" in e for e in errs)


def test_cli_check_and_build(tmp_path):
    assert icm2mv.main(["check", str(EXAMPLE)]) == 0
    assert icm2mv.main(["build", str(EXAMPLE), "--target", "main.sem", "--out", str(tmp_path)]) == 0
    assert (tmp_path / "genie_space.json").exists()
    assert len(list(tmp_path.glob("*.sql"))) == 3
