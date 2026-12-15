# Setup

Run once, on your own machine.

1. Install the Databricks CLI and log in with OAuth (no tokens in files):

   ```bash
   databricks auth login --host https://<your-workspace>.azuredatabricks.net
   ```

2. Tell the scripts which SQL warehouse to use. Copy the example settings file and fill in
   your warehouse id (SQL Warehouses > your warehouse > Overview). Git ignores `.env.local`.

   ```bash
   cp settings.example.env .env.local
   ```

3. Create the catalog `icm_bench` once in the UI (Catalog > Create catalog), with a storage
   location your metastore accepts. The CLI can't create it when the metastore has no storage root.
   To use another catalog, set `catalog` in `databricks.yml`.

4. Validate and deploy the bundle:

   ```bash
   databricks bundle validate -t dev
   databricks bundle deploy -t dev
   ```

5. Set budget alerts at $50 and $80 in the account console (Usage > Budgets).
