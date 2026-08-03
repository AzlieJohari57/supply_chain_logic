# Databricks notebook source
# Phase 1 — Bronze: raw 1:1 copy of each source parquet file into Delta.
# No joins, no filtering, no fixing anything here — mirror the source exactly.
#
# Prereq: all 14 files from sandbox/data/ uploaded to
# /Volumes/havi_sandbox/bronze/raw_files/ (Catalog Explorer → volume → Upload,
# or `databricks fs cp sandbox/data/*.parquet dbfs:/Volumes/havi_sandbox/bronze/raw_files/`).

# COMMAND ----------

from pyspark.sql.functions import current_timestamp

dbutils.widgets.text("catalog", "supply_chain_project_stg")
CATALOG = dbutils.widgets.get("catalog")

VOLUME_PATH = f"/Volumes/{CATALOG}/bronze/raw_files"
SCHEMA = "bronze"

TABLES = [
    "dim_customer",
    "dim_item",
    "dim_location",
    "dim_sourcing",
    "dim_supplier",
    "dp_forecast",
    "sap_goods_issue",
    "sap_goods_receipt",
    "sap_orders",
    "sap_purchase_orders",
    "sap_waste",
    "tms_shipments",
    "wms_item_master",
    "wms_picks",
]

# COMMAND ----------

for name in TABLES:
    df = spark.read.parquet(f"{VOLUME_PATH}/{name}.parquet")
    df = df.withColumn("_ingested_at", current_timestamp())
    df.write.format("delta").mode("overwrite").saveAsTable(
        f"{CATALOG}.{SCHEMA}.{name}"
    )
    print(f"{name}: {df.count()} rows -> {CATALOG}.{SCHEMA}.{name}")

# COMMAND ----------

# Sanity check — row counts per table, same shape as the source parquet files
for name in TABLES:
    n = spark.table(f"{CATALOG}.{SCHEMA}.{name}").count()
    print(f"{name}: {n}")
