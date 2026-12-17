"""Change-cost check: print the Fiscal year Page's SQL line and net revenue by fiscal_year.

    python results/ontology/fy_check.py <label>
"""

import json
import os
import sys

from databricks.sdk import WorkspaceClient

w = WorkspaceClient()
api = w.api_client
doms = {d["tag_key"]: d for d in api.do("GET", "/api/2.0/domains").get("domains", [])}
lst = api.do("GET", "/api/2.0/knowledge/pages", query={
    "filter": f'domain = "{doms["dev_Company"]["name"]}"', "page_size": 100}).get("pages", [])
p = next(p for p in lst if p.get("display_name") == "Fiscal year")
body = api.do("GET", f"/api/2.0/knowledge/{p['name']}")["body"]
sql_line = next(ln for ln in body.splitlines() if "ADD_MONTHS" in ln)

r = w.statement_execution.execute_statement(
    statement="SELECT fiscal_year, MEASURE(`Net revenue`) AS net_revenue "
              "FROM icm_bench.dev_blanskiy_bench.dev_lineitem_metrics GROUP BY ALL ORDER BY 1",
    warehouse_id=os.environ["ICM_WAREHOUSE_ID"], wait_timeout="50s")
if r.status.error:
    raise SystemExit(r.status.error.message)
rows = r.result.data_array or []
print(json.dumps({"label": sys.argv[1], "page_sql": sql_line.strip(), "rows": rows}, indent=1))
