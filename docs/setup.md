# Setup

Run once, on your own machine.

1. Install the Databricks CLI and log in with OAuth (no tokens in files):

   ```bash
   databricks auth login --host https://adb-7405606630901588.8.azuredatabricks.net
   ```

2. Create the study catalog (once). Skip if you use an existing catalog and set `catalog` in `databricks.yml`.

   ```sql
   CREATE CATALOG IF NOT EXISTS icm_bench;
   ```

3. Validate and deploy the bundle:

   ```bash
   databricks bundle validate -t dev
   databricks bundle deploy -t dev
   ```

4. Set budget alerts at $50 and $80 in the account console (Usage > Budgets).
