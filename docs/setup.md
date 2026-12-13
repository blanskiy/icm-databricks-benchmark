# Setup

Run once, on your own machine.

1. Install the Databricks CLI and log in with OAuth (no tokens in files):

   ```bash
   databricks auth login --host https://adb-7405606630901588.8.azuredatabricks.net
   ```

2. Pick a catalog. The bundle uses the workspace's own catalog, which has default storage,
   and creates a schema `icm_bench` in it. To use another catalog, set `catalog` in `databricks.yml`.
   (Creating a new catalog needs a storage location or Default Storage in the UI.)

3. Validate and deploy the bundle:

   ```bash
   databricks bundle validate -t dev
   databricks bundle deploy -t dev
   ```

4. Set budget alerts at $50 and $80 in the account console (Usage > Budgets).
