"""Offline tests for toolkit/icm2ontology: parse the example, then plan and apply against a fake
workspace that keeps domains, tag policies and Pages in memory."""

import importlib.util
import shutil
import sys
import uuid
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
TOOL = ROOT / "toolkit" / "icm2ontology"
EXAMPLE = TOOL / "example" / "ontology"

spec = importlib.util.spec_from_file_location("icm2ontology", TOOL / "icm2ontology.py")
onto_mod = importlib.util.module_from_spec(spec)
sys.modules["icm2ontology"] = onto_mod
spec.loader.exec_module(onto_mod)

TARGET = "main.demo"


class FakeAPI:
    def __init__(self):
        self.policies, self.domains, self.pages, self.calls = set(), {}, {}, []

    def do(self, method, path, query=None, body=None):
        self.calls.append((method, path))
        if path == "/api/2.1/tag-policies":
            if method == "POST":
                self.policies.add(body["tag_key"])
                return body
            return {"tag_policies": [{"tag_key": k} for k in self.policies]}
        if path == "/api/2.0/domains":
            if method == "POST":
                assert body["tag_key"] in self.policies, "domain needs its tag policy first"
                did = uuid.uuid4().hex
                d = {**body, "name": f"domains/{did}", "effective_draft": body.get("draft", True)}
                self.domains[d["name"]] = d
                return d
            return {"domains": list(self.domains.values())}
        if path.startswith("/api/2.0/domains/"):
            name = path[len("/api/2.0/"):]
            self.domains[name].update(body)
            return self.domains[name]
        if path == "/api/2.0/knowledge/pages":
            if method == "POST":
                assert body["domain"] in self.domains
                p = {**body, "name": f"pages/{uuid.uuid4()}"}
                self.pages[p["name"]] = p
                return p
            dom = query["filter"].split('"')[1]
            return {"pages": [{k: v for k, v in p.items() if k not in ("body", "synonyms")}
                              for p in self.pages.values() if p["domain"] == dom]}
        if path.startswith("/api/2.0/knowledge/pages/"):
            name = path[len("/api/2.0/knowledge/"):]
            if method == "PATCH":
                self.pages[name].update(body)
            return self.pages[name]
        if path == "/api/2.0/entity-tag-assignments" and method == "POST":
            return body
        raise AssertionError(f"unexpected call {method} {path}")


class FakeLive(onto_mod.Live):
    def __init__(self):
        self.api, self.w, self.warehouse = FakeAPI(), None, None


@pytest.fixture()
def onto():
    o = onto_mod.parse(EXAMPLE, "dev_")
    onto_mod.resolve_target(o, TARGET)
    return o


def test_example_parses_clean(onto):
    assert onto.errors == []
    assert set(onto.domains) == {"dev_Company", "dev_Finance", "dev_Sales"}
    titles = {p.title for p in onto.pages}
    assert {"Net revenue", "Fiscal year", "Answer rules", "TPC-H sample data"} <= titles
    assert len(onto.views) == 3 and onto.agent.title.startswith("[dev] ")


def test_metric_page_comes_from_metrics_md(onto):
    pg = next(p for p in onto.pages if p.title == "Net revenue")
    assert pg.domain == "dev_Company" and pg.certified
    assert "l_returnflag <> 'R'" in pg.body
    assert "main.demo.dev_lineitem_metrics" in pg.body
    assert onto_mod.FOOTER in pg.full_body() and "metrics.md" in pg.full_body()


def test_view_domains_follow_its_metrics(onto):
    v = next(v for v in onto.views if v.name == "dev_lineitem_metrics")
    assert v.domains == ["dev_Company", "dev_Finance", "dev_Sales"]
    assert v.certified is False  # Late lines is not certified, so the view is not either


def test_unassigned_metric_fails(tmp_path):
    shutil.copytree(EXAMPLE, tmp_path / "o")
    sem = Path(onto_mod.icm2mv.__file__).parent / "example" / "semantic"
    a = tmp_path / "o" / "assets.md"
    text = a.read_text().replace("| Return rate | Return rate | Finance | yes |\n", "")
    a.write_text(text.replace("../../../icm2mv/example/semantic", str(sem)))
    errs = onto_mod.parse(tmp_path / "o").errors
    assert any("'Return rate' has no domain" in e for e in errs)


def test_duplicate_page_fails(tmp_path):
    shutil.copytree(EXAMPLE, tmp_path / "o")
    sem = Path(onto_mod.icm2mv.__file__).parent / "example" / "semantic"
    a = tmp_path / "o" / "assets.md"
    a.write_text(a.read_text().replace("../../../icm2mv/example/semantic", str(sem)))
    (tmp_path / "o" / "pages" / "nr.md").write_text(
        "---\ntitle: Net revenue\ndomain: Company\n---\nA second definition.\n")
    errs = onto_mod.parse(tmp_path / "o").errors
    assert any("Net revenue" in e and "Keep one" in e for e in errs)


def run_all(live, acts):
    for x in acts:
        if x.run:
            x.run(live)


def test_apply_then_plan_is_clean(onto):
    live = FakeLive()
    acts, drift = onto_mod.plan(onto, live, TARGET, with_views=False)
    kinds = [a.kind for a in acts if a.run]
    assert kinds.count("create governed tag") == 3
    assert kinds.count("create domain") == 3
    assert kinds.count("create Page") == len(onto.pages)
    assert drift == []
    run_all(live, acts)
    acts2, drift2 = onto_mod.plan(onto, live, TARGET, with_views=False)
    assert [a for a in acts2 if a.run] == [] and drift2 == []


def test_drift_finds_ui_edits(onto):
    live = FakeLive()
    run_all(live, onto_mod.plan(onto, live, TARGET, with_views=False)[0])
    api = live.api
    # 1. someone edits a generated Page body in the UI
    p = next(p for p in api.pages.values() if p["display_name"] == "Net revenue")
    p["body"] = p["body"].replace("Returned lines excluded.", "Returned lines included.")
    # 2. someone changes a domain description
    d = next(d for d in api.domains.values() if d["tag_key"] == "dev_Sales")
    d["description"] = "Edited in the UI"
    # 3. an agent saves a draft Page
    api.pages["pages/x"] = {"name": "pages/x", "domain": d["name"], "display_name": "Churn",
                            "body": "A customer with no order in 12 months.", "state": "DRAFT",
                            "synonyms": ["attrition"]}
    acts, drift = onto_mod.plan(onto, live, TARGET, with_views=False)
    text = "\n".join(drift)
    assert "Net revenue: body changed outside Git" in text
    assert "domain dev_Sales: description" in text
    assert "Churn: draft Page" in text
    run_all(live, acts)  # apply puts Git back; the unknown draft Page stays untouched
    _, drift2 = onto_mod.plan(onto, live, TARGET, with_views=False)
    assert drift2 == ["Page dev_Sales / Churn: draft Page from the UI or an agent"]
    prop = onto_mod.proposal(api.pages["pages/x"], "dev_Sales", "dev_")
    assert "title: Churn" in prop and "domain: Sales" in prop


def test_footer_names_repo_path(onto):
    pg = next(p for p in onto.pages if p.title == "Net revenue")
    assert pg.source == "toolkit/icm2mv/example/semantic/metrics.md"
    hand = next(p for p in onto.pages if p.title == "TPC-H sample data")
    assert hand.source == "toolkit/icm2ontology/example/ontology/pages/tpch-data-source.md"


def test_tag_agent_uses_id_from_upsert(onto):
    """list_spaces lags after a create: tagging must not depend on finding the new space."""
    live = FakeLive()
    live.agent_id = "space123"
    live.genie_id = lambda title: pytest.fail("should not look the space up")
    live.genie_tags = lambda sid: {}
    onto_mod._tag_agent(live, onto.agent)
    posts = [c for c in live.api.calls if c[1] == "/api/2.0/entity-tag-assignments"]
    assert len(posts) == len(onto.agent.domains) + (1 if onto.agent.certified else 0)


def test_view_replace_sets_tags_again(onto):
    """CREATE OR REPLACE drops view tags, so the replace step must tag the view after it."""
    live = FakeLive()
    stmts = []
    live.sql = stmts.append
    v = next(v for v in onto.views if v.name == "dev_orders_metrics")
    tags = {onto_mod.MANAGED_TAG: "icm2ontology", "dev_Sales": "", onto_mod.CERT_TAG: "certified"}
    onto_mod._replace_view(live, TARGET, v, tags)
    assert stmts[0].upper().lstrip().startswith("CREATE OR REPLACE")
    assert len(stmts) == 4 and all("SET TAGS" in s for s in stmts[1:])


def test_git_change_is_not_drift(onto):
    """A rule changed in Git shows as an edit, not as a Page edited outside Git."""
    live = FakeLive()
    run_all(live, onto_mod.plan(onto, live, TARGET, with_views=False)[0])
    pg = next(p for p in onto.pages if p.title == "Fiscal year")
    pg.body += "\n\nChanged in Git."
    acts, drift = onto_mod.plan(onto, live, TARGET, with_views=False)
    assert [(a.kind, a.target) for a in acts if a.run] == [("edit Page", "dev_Company / Fiscal year")]
    assert drift == []


def test_rev_detects_description_and_synonym_edits(onto):
    live = FakeLive()
    run_all(live, onto_mod.plan(onto, live, TARGET, with_views=False)[0])
    p = next(p for p in live.api.pages.values() if p["display_name"] == "Order count")
    assert not onto_mod.edited_outside_git(p)
    p["synonyms"] = p["synonyms"] + ["purchases"]
    assert onto_mod.edited_outside_git(p)
