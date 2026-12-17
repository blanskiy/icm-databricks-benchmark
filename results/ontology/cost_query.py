import os

from databricks.sdk import WorkspaceClient

w = WorkspaceClient(); wh = os.environ["ICM_WAREHOUSE_ID"]
q = f"""SELECT u.sku_name, SUM(u.usage_quantity) AS dbus,
  SUM(u.usage_quantity * p.pricing.effective_list.default) AS usd_list
FROM system.billing.usage u
LEFT JOIN system.billing.list_prices p ON u.sku_name = p.sku_name AND u.cloud = p.cloud
  AND u.usage_start_time >= p.price_start_time AND (p.price_end_time IS NULL OR u.usage_start_time < p.price_end_time)
WHERE u.usage_metadata.warehouse_id = '{wh}' AND u.usage_start_time >= '2026-12-17T17:15:00'
GROUP BY ALL"""
r = w.statement_execution.execute_statement(statement=q, warehouse_id=wh, wait_timeout="50s")
print(r.status.state, r.status.error.message if r.status.error else "", r.result.data_array if r.result else None)
