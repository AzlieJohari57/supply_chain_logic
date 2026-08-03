# Databricks notebook source
# Phase 2 — Silver.
#
# What this notebook does: reads each Bronze table, applies ONE specific fix
# per table (only where a fix is needed), writes the result to Silver.
#
# Still one table per Bronze source (11 untouched + 3 fixed = 14 in, 14 out,
# plus 1 new data-quality table). No joining tables together yet — that's
# Gold's job, later.

# COMMAND ----------

import pyspark.sql.functions as F

dbutils.widgets.text("catalog", "supply_chain_project_stg")
CATALOG = dbutils.widgets.get("catalog")

# COMMAND ----------

# ---------------------------------------------------------------------------
# STEP 1 — copy these 11 tables from Bronze to Silver, no changes.
#
# Why no changes: none of these 11 have a planted issue, so there's nothing
# to fix. (In a real project you'd still cast types / dedupe here — this
# dataset just doesn't need that.)
# ---------------------------------------------------------------------------

PASSTHROUGH_TABLES = [
    "dim_location",
    "dim_customer",
    "dim_sourcing",
    "dim_supplier",
    "sap_orders",
    "sap_goods_issue",
    "tms_shipments",
    "dp_forecast",
    "sap_purchase_orders",
    "sap_goods_receipt",
    "sap_waste",
]

for name in PASSTHROUGH_TABLES:
    df = spark.table(f"{CATALOG}.bronze.{name}")
    df.write.format("delta").mode("overwrite").saveAsTable(f"{CATALOG}.silver.{name}")
    print(f"{name}: {df.count()} rows -> {CATALOG}.silver.{name}")

# COMMAND ----------

# ---------------------------------------------------------------------------
# STEP 2 — dim_item: add ONE new column, shelf_life_known (true/false).
#
# Everything else about dim_item stays exactly as it is in Bronze — same
# rows, same SCD2 history (valid_from/valid_to/is_current), nothing removed.
#
# Why add this column: PACK-CLAM-BM has a null shelf_life_days (planted issue
# #2). We do NOT fill in a fake number for it — that would quietly break any
# waste/FEFO calculation later without anyone noticing. Instead, this new
# column just says true/false: "do we actually know this item's shelf life?"
# so Gold-layer queries can check that column instead of guessing.
# ---------------------------------------------------------------------------

dim_item_bronze = spark.table(f"{CATALOG}.bronze.dim_item")

dim_item_silver = dim_item_bronze.withColumn(
    "shelf_life_known", F.col("shelf_life_days").isNotNull()
)

dim_item_silver.write.format("delta").mode("overwrite").saveAsTable(
    f"{CATALOG}.silver.dim_item"
)
print(f"dim_item: {dim_item_silver.count()} rows -> {CATALOG}.silver.dim_item")

# COMMAND ----------

# Create a VIEW called dim_item_current — same data as dim_item, just
# pre-filtered to is_current = true.
#
# Why: dim_item has multiple rows per item (SCD2 history). Most queries only
# want "today's" version of each item, not every past version too. Rather
# than make everyone remember to add WHERE is_current = true themselves, this
# view does it once — query dim_item_current and you always get one row per
# item, automatically.
spark.sql(f"""
    CREATE OR REPLACE VIEW {CATALOG}.silver.dim_item_current AS
    SELECT * FROM {CATALOG}.silver.dim_item
    WHERE is_current = true
""")
print(f"view created: {CATALOG}.silver.dim_item_current")

# COMMAND ----------

# ---------------------------------------------------------------------------
# STEP 3 — two things: copy wms_item_master through unchanged, then build a
# brand NEW table, dq_unit_drift, that lists every item where it disagrees
# with dim_item.
#
# Why: planted issue #1 — CHKN-FIL shows 48 units/case in SAP (dim_item) but
# 36 in the warehouse app's own copy (wms_item_master). Both tables still
# "believe" their own number, so we don't silently pick one and delete the
# other. We keep wms_item_master exactly as-is, and separately write down
# which items disagree and by how much, so the mismatch is visible instead
# of hidden.
# ---------------------------------------------------------------------------

wms_item_master_bronze = spark.table(f"{CATALOG}.bronze.wms_item_master")
wms_item_master_bronze.write.format("delta").mode("overwrite").saveAsTable(
    f"{CATALOG}.silver.wms_item_master"
)
print(f"wms_item_master: {wms_item_master_bronze.count()} rows -> {CATALOG}.silver.wms_item_master")

# COMMAND ----------

# Join dim_item_current to wms_item_master on item_code, keep only rows where
# units_per_case differs between the two, write those rows to dq_unit_drift.
dim_item_current = spark.table(f"{CATALOG}.silver.dim_item_current")
wms_item_master = spark.table(f"{CATALOG}.silver.wms_item_master")

dq_unit_drift = (
    dim_item_current.alias("sap")
    .join(wms_item_master.alias("wms"), on="item_code")
    .where(F.col("sap.units_per_case") != F.col("wms.units_per_case"))
    .select(
        "item_code",
        F.col("sap.units_per_case").alias("sap_units_per_case"),
        F.col("wms.units_per_case").alias("wms_units_per_case"),
        "wms.last_sync_ts",
        F.current_timestamp().alias("flagged_at"),
    )
)

dq_unit_drift.write.format("delta").mode("overwrite").saveAsTable(
    f"{CATALOG}.silver.dq_unit_drift"
)
print(f"dq_unit_drift: {dq_unit_drift.count()} rows -> {CATALOG}.silver.dq_unit_drift")
dq_unit_drift.show()

# COMMAND ----------

# ---------------------------------------------------------------------------
# STEP 4 — wms_picks: combine multiple rows into one row per order line.
#
# The problem: wms_picks can have MORE THAN ONE row for the same order line
# (a big order sometimes needs a second or third bin to fulfill it).
# sap_orders/sap_goods_issue only ever have ONE row per line. If you joined
# them as-is, every split line would get double- or triple-counted.
#
# The fix: group wms_picks by (order_id, line_no, item_code) — add up the
# case quantities and costs across however many pick tasks it took, and count
# how many tasks that was. Result: exactly one row per order line, matching
# sap_orders' grain, safe to join later.
# ---------------------------------------------------------------------------

wms_picks_bronze = spark.table(f"{CATALOG}.bronze.wms_picks")

wms_picks_silver = wms_picks_bronze.groupBy("order_id", "line_no", "item_code").agg(
    F.sum("qty_cases_picked").alias("qty_cases_confirmed"),
    F.sum("handling_cost_myr").alias("handling_cost_myr"),
    F.count("*").alias("pick_tasks"),
    F.max(F.col("short_pick_reason").isNotNull()).alias("had_short_pick"),
)

wms_picks_silver.write.format("delta").mode("overwrite").saveAsTable(
    f"{CATALOG}.silver.wms_picks"
)
print(f"wms_picks: {wms_picks_bronze.count()} bronze rows -> {wms_picks_silver.count()} silver rows (line grain) -> {CATALOG}.silver.wms_picks")

# COMMAND ----------

# ---------------------------------------------------------------------------
# Sanity check — row counts for everything Silver produced.
# ---------------------------------------------------------------------------

ALL_SILVER_TABLES = PASSTHROUGH_TABLES + ["dim_item", "wms_item_master", "wms_picks", "dq_unit_drift"]

for name in ALL_SILVER_TABLES:
    n = spark.table(f"{CATALOG}.silver.{name}").count()
    print(f"{name}: {n}")
