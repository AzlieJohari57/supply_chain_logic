# Project: Medallion Warehouse on Databricks + Power BI Dashboard

End-to-end build: parquet sandbox data → Databricks (Free Edition) →
Bronze/Silver/Gold Delta tables → Power BI dashboard on the Gold layer.

Source data: `sandbox/data/*.parquet` (see `.claude/skills/supply-chain-sandbox`
for full schema/grain/planted issues — read that before building Silver).

## Architecture

```
sandbox/data/*.parquet
        │  upload to Unity Catalog Volume
        ▼
BRONZE   raw 1:1 copy of each source table, Delta, append-only, +_ingested_at
        │  clean, dedupe, fix grain, resolve planted issues
        ▼
SILVER   conformed tables: correct types, SCD2 handled, drift resolved,
         nulls flagged not silently dropped
        │  join across systems, aggregate to business grain
        ▼
GOLD     star schema: fact_deliveries, fact_cost_to_serve, fact_sourcing,
         dim_item, dim_location, dim_date ... one row per reporting grain
        │  SQL warehouse connection
        ▼
Power BI dashboard (Import mode from Gold)
```

## Phase 0 — Databricks Free Edition setup

1. Sign up at databricks.com (Free Edition, formerly Community Edition).
2. Create a Unity Catalog **catalog** (e.g. `havi_sandbox`) and **schema**
   per layer: `havi_sandbox.bronze`, `havi_sandbox.silver`, `havi_sandbox.gold`.
3. Create a **Volume** for raw file landing, e.g.
   `havi_sandbox.bronze.raw_files`.
4. Upload the 14 parquet files from `sandbox/data/` into that volume
   (Catalog Explorer → volume → Upload, or `databricks fs cp` via CLI).
5. Confirm you have a **SQL Warehouse** (serverless, free tier includes one)
   — this is what Power BI will connect to later. Note its **HTTP Path** and
   **Server Hostname** now (SQL Warehouse → Connection details).

## Phase 1 — Bronze (raw ingest notebook)

One notebook, one cell per source table (or a loop). For each file:

```python
df = spark.read.parquet(f"/Volumes/havi_sandbox/bronze/raw_files/{name}.parquet")
df = df.withColumn("_ingested_at", current_timestamp())
df.write.format("delta").mode("overwrite") \
    .saveAsTable(f"havi_sandbox.bronze.{name}")
```

Rules for Bronze:
- No joins, no filtering, no fixing anything — mirror the source exactly.
- One Delta table per parquet file, same column names/types as source.
- This is the layer you'd re-point at a real nightly land job later.

## Phase 2 — Silver (conform + resolve known issues)

This is where the dataset's planted problems and grain quirks get handled
explicitly — don't silently "fix" them, resolve them with a documented rule:

| Issue | Table(s) | Silver rule |
|---|---|---|
| `dim_item` is SCD2 | `dim_item` | keep full history; add a helper view/table that resolves "current" via `is_current`, and support point-in-time joins via `valid_from`/`valid_to` |
| `CHKN-FIL` unit drift | `dim_item` vs `wms_item_master` | pick SAP (`dim_item`) as source of truth for `units_per_case`; log the mismatch to a `silver.dq_unit_drift` table, don't discard it |
| `PACK-CLAM-BM` null shelf life | `dim_item` | leave null, but flag it (`shelf_life_known` boolean) so Gold-layer waste/FEFO logic doesn't silently miscalculate |
| `wms_picks` fans out vs `sap_orders` line grain | `wms_picks`, `sap_orders` | aggregate picks to line grain (`sum(qty_cases_picked)`, `count(*) as pick_tasks`) before joining upward |
| `tms_shipments` is one row per order, `sap_orders`/`sap_goods_issue` per line | all three | join shipment attributes onto the line grain (fan-out is expected — order-line is the finest common grain for Deliver) |
| `dw_load_ts` batch lag | all transactional tables | keep both the event timestamp and `dw_load_ts`; don't collapse to one "date" column |

Output: one cleaned Delta table per Bronze source, same grain, in
`havi_sandbox.silver`, plus small `dq_*` tables capturing anything a rule
above overrode.

## Phase 3 — Gold (star schema for the dashboard)

Design tables to match KPIs, not source systems. Suggested set:

**Dimensions**
- `dim_item` (current row only, from resolved Silver SCD2)
- `dim_location` (DC + restaurants)
- `dim_supplier`
- `dim_date`

**Facts** (grain = order line unless noted)
- `fact_delivery` — join `sap_orders` + `sap_goods_issue` (+ agg'd
  `wms_picks`) + `tms_shipments` (fanned onto line grain). Carries
  ordered/confirmed qty, ship dates, temp excursion flag, handling cost.
  → drives **case fill rate**, **OTIF**, **cold chain**.
- `fact_cost_to_serve` — `fact_delivery` + allocated `freight_cost_myr`
  (pick one allocation rule — by case count is simplest — and document it
  in the notebook, since exercise 15 in the sandbox skill shows this
  changes the answer).
- `fact_sourcing` — `sap_purchase_orders` + `sap_goods_receipt`.
  → drives **supplier fill rate / on-time receipt**.
- `fact_forecast_accuracy` — `dp_forecast` joined to actual demand from
  `sap_orders`. → drives **MAPE and bias per item**.
- `fact_waste` — `sap_waste` vs `sap_goods_issue`. → drives **waste %**.

Write these with `CREATE OR REPLACE TABLE ... AS SELECT` (CTAS) so the Gold
build is just re-running the notebook — no incremental logic needed at this
scale.

## Phase 4 — Power BI connection

1. In Power BI Desktop: **Get Data → Azure Databricks** (or "Databricks" in
   newer versions).
2. Server hostname + HTTP path from Phase 0 step 5.
3. Auth: **Personal Access Token** (Databricks → User Settings → Developer →
   Access tokens → generate).
4. Pick **Import** mode (dataset is tiny — no need for DirectQuery).
5. Select only the `havi_sandbox.gold.*` tables — never point Power BI at
   Bronze/Silver.
6. Build relationships in Power BI's model view matching the star schema
   (fact tables → dim tables on the natural keys).

> Free Edition caveat: verify external client (ODBC/Power BI) access to the
> SQL Warehouse is actually enabled on your account before building the
> whole pipeline around it — Databricks has changed what Free Edition allows
> here over time. Test the connection at the end of Phase 0, not after
> building Gold.

## Phase 5 — Dashboard

One page per KPI family, each a small set of visuals, not everything at once:

- **Delivery performance** — Case fill rate, OTIF (both definitions from
  exercise 2 — show side by side so the gap itself is visible), trend by
  week.
- **Cold chain / quality** — temp excursion count by lane, waste % by item
  with shelf-life-known flag called out.
- **Cost to serve** — cost per case by item/restaurant, handling vs freight
  split.
- **Sourcing** — supplier receipt fill rate, on-time receipt rate, by
  supplier.
- **Forecast** — MAPE by item, bias by item (the two should disagree for one
  item — that's the point of exercise 12).

Keep filters (date range, restaurant, item, temp zone) as slicers shared
across pages via a bookmark or sync slicers, not duplicated per page.

## Out of scope — automation + alerting

Job scheduling and SQL Alerts are **not available on Databricks Free
Edition**, so Phase 6 (automate + alert) is dropped from this project.
Bronze → Silver → Gold notebooks are run manually, in order, each time. If
this ever moves to a paid workspace, that phase would slot back in exactly
where it was — chained Job tasks + a Job-failure notification + one SQL
Alert on a KPI (e.g. `OTIF < 90%`) — but it's not part of this build.

## Build order / status tracker

Update this checklist as you go — it's the source of truth for "what's done"
across sessions.

- [ ] Phase 0 — Databricks Free Edition workspace + catalog + volume + SQL warehouse
- [ ] Phase 1 — Bronze notebook, all 14 tables landed
- [ ] Phase 2 — Silver notebook, planted issues resolved and documented
- [ ] Phase 3 — Gold star schema built
- [ ] Phase 4 — Power BI connected, model relationships set
- [ ] Phase 5 — Dashboard pages built

---

## Instructions for a new Claude Code session

Paste this at the start of a fresh session to resume the project:

```
I'm building an end-to-end data project: sandbox/data/*.parquet (schema
documented in .claude/skills/supply-chain-sandbox) loaded into Databricks
Free Edition using medallion architecture (bronze/silver/gold as Delta
tables in Unity Catalog), then Power BI connected to the gold layer for a
KPI dashboard.

The full plan, phase-by-phase steps, and a status checklist live in
databricks_medallion_project/README.md — read that file first.

Check the checklist at the bottom of that file to see what's already done,
then help me with the next unchecked phase. Update the checklist as phases
complete.
```
