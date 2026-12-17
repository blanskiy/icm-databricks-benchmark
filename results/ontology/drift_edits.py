"""Drift test: three edits made outside Git through the REST API, standing in for UI edits.

    python results/ontology/drift_edits.py edit      make the 3 edits
    python results/ontology/drift_edits.py cleanup   delete the Churn draft Page

Touches only the dev_ domains that icm2ontology made.
"""

import json
import sys

from databricks.sdk import WorkspaceClient

w = WorkspaceClient()
api = w.api_client
doms = {d["tag_key"]: d for d in api.do("GET", "/api/2.0/domains").get("domains", [])}


def page(domain_key: str, title: str) -> dict | None:
    lst = api.do("GET", "/api/2.0/knowledge/pages", query={
        "filter": f'domain = "{doms[domain_key]["name"]}"', "page_size": 100}).get("pages", [])
    hit = next((p for p in lst if p.get("display_name") == title), None)
    return api.do("GET", f"/api/2.0/knowledge/{hit['name']}") if hit else None


def edit():
    # (a) change a business rule in a generated Page
    p = page("dev_Company", "Net revenue")
    body = p["body"].replace("Returned lines excluded.", "Returned lines included.")
    assert body != p["body"], "expected text 'Returned lines excluded.' not found in the Page"
    api.do("PATCH", f"/api/2.0/knowledge/{p['name']}", query={"update_mask": "body"},
           body={"body": body})
    print("a) edited Page dev_Company / Net revenue")
    # (b) change a domain description
    d = doms["dev_Sales"]
    api.do("PATCH", f"/api/2.0/{d['name']}", query={"update_mask": "description"},
           body={"description": "Edited in the UI"})
    print("b) edited domain dev_Sales description")
    # (c) a draft Page, as an agent would save through ontology_create_page
    r = api.do("POST", "/api/2.0/knowledge/pages", body={
        "domain": d["name"], "display_name": "Churn",
        "description": "A customer with no order in 12 months.",
        "body": "A customer with no order in 12 months.", "state": "DRAFT"})
    print("c) created DRAFT Page dev_Sales / Churn", r.get("name"))


def cleanup():
    p = page("dev_Sales", "Churn")
    if p is None:
        print("no Churn Page")
        return
    api.do("DELETE", f"/api/2.0/knowledge/{p['name']}")
    print("deleted", p["name"])


if __name__ == "__main__":
    {"edit": edit, "cleanup": cleanup}[sys.argv[1]]()
    print(json.dumps({"ok": True}))
