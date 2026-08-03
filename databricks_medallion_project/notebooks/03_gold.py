# Databricks notebook source
# Phase 3 — Gold.
#
# What this notebook does: joins Silver tables together into a star schema —
# 4 dimension tables + 5 fact tables, one CREATE OR REPLACE TABLE ... AS
# SELECT (CTAS) per table. This is the layer Power BI will connect to later
# (never Bronze/Silver directly).
#
# Facts carry raw quantities/timestamps, not pre-computed %s (fill rate,
# OTIF, MAPE, waste %) — those are left as measures for Power BI to compute,
# same way a real star schema keeps facts additive and puts ratios in the
# BI layer.

# COMMAND ----------

dbutils.widgets.text("catalog", "supply_chain_project_stg")
CATALOG = dbutils.widgets.get("catalog")

# COMMAND ----------

# ---------------------------------------------------------------------------
# DIM 1 — dim_item: one row per item (current version only).
#
# Logic: reads from silver.dim_item_current (the view that already filters
# SCD2 history down to is_current = true) — Gold never needs the old
# versions, only Silver does (for point-in-time joins, if anyone needs those).
#
# Business reason: whoever builds a Power BI item filter/slicer wants to pick
# "Fries" once, not once per historical case-pack version of Fries. A
# reporting dimension should always be one row = one real-world thing.
# ---------------------------------------------------------------------------

spark.sql(f"""
CREATE OR REPLACE TABLE {CATALOG}.gold.dim_item AS
SELECT
    item_code,
    item_desc,
    temp_zone,
    units_per_case,
    shelf_life_days,
    shelf_life_known,
    supplier_code
FROM {CATALOG}.silver.dim_item_current
""")
print(f"{CATALOG}.gold.dim_item created")
display(spark.table(f"{CATALOG}.gold.dim_item"))

# COMMAND ----------

# ---------------------------------------------------------------------------
# DIM 2 — dim_location: one row per DC/restaurant. Straight copy, no changes.
#
# Business reason: every dashboard page needs a "which restaurant" filter
# (case fill rate by restaurant, cost per restaurant, etc.) — this is what
# that filter and every restaurant-name label on a chart points back to.
# ---------------------------------------------------------------------------

spark.sql(f"""
CREATE OR REPLACE TABLE {CATALOG}.gold.dim_location AS
SELECT loc_code, loc_name, loc_type, state, temp_capability
FROM {CATALOG}.silver.dim_location
""")
print(f"{CATALOG}.gold.dim_location created")
display(spark.table(f"{CATALOG}.gold.dim_location"))

# COMMAND ----------

# ---------------------------------------------------------------------------
# DIM 3 — dim_supplier: one row per supplier. Straight copy, no changes.
#
# Business reason: the Sourcing dashboard page ranks suppliers by fill rate
# and on-time receipt (per README Phase 5) — this table is what supplies the
# supplier name/category on that ranking, instead of a bare supplier_code.
# ---------------------------------------------------------------------------

spark.sql(f"""
CREATE OR REPLACE TABLE {CATALOG}.gold.dim_supplier AS
SELECT supplier_code, supplier_name, category, lead_time_days
FROM {CATALOG}.silver.dim_supplier
""")
print(f"{CATALOG}.gold.dim_supplier created")
display(spark.table(f"{CATALOG}.gold.dim_supplier"))

# COMMAND ----------

# ---------------------------------------------------------------------------
# DIM 4 — dim_date: one row per calendar day. Doesn't come from any source
# table — we generate it, since every fact table needs a shared date to
# filter/group by (a slicer in Power BI needs one table to control them all).
#
# Range is wider than the 60 days of order data on purpose — forecasts are
# created 7 days before the date they predict, and waste can be disposed of
# up to ~10 days after delivery, so the calendar needs padding on both ends.
#
# Business reason: the README's dashboard filter list (date range, restaurant,
# item, temp zone) needs to stay in sync across every page via ONE shared
# date slicer. Without a single date table, each chart would filter on its
# own date column independently, and "last 7 days" could mean five different
# things across five charts.
# ---------------------------------------------------------------------------

spark.sql(f"""
CREATE OR REPLACE TABLE {CATALOG}.gold.dim_date AS
SELECT
    date_key,
    year(date_key)                  AS year,
    month(date_key)                 AS month,
    date_format(date_key, 'MMMM')   AS month_name,
    day(date_key)                   AS day,
    dayofweek(date_key)             AS day_of_week,   -- 1=Sunday ... 7=Saturday
    date_format(date_key, 'EEEE')   AS day_name,
    dayofweek(date_key) IN (1, 7)   AS is_weekend,
    weekofyear(date_key)            AS week_of_year
FROM (
    SELECT explode(sequence(to_date('2026-04-15'), to_date('2026-09-30'), interval 1 day)) AS date_key
)
""")
print(f"{CATALOG}.gold.dim_date created")
display(spark.table(f"{CATALOG}.gold.dim_date"))

# COMMAND ----------

# ---------------------------------------------------------------------------
# FACT 1 — fact_delivery, grain = one row per order line.
#
# Objective: show what happened to every single order line, start to finish —
# ordered, picked, shipped, delivered.
#
# Business question: did the restaurant get what it ordered, on time, and
# without a temperature problem?
#
# Logic: start with sap_orders (what was asked for), then attach:
#   sap_goods_issue -> what actually got delivered + the handling cost
#   wms_picks       -> how many pick attempts it took, and whether any
#                      pick came up short (already rolled up to one row
#                      per line back in Silver)
#   tms_shipments   -> which truck, planned vs actual times, distance,
#                      freight cost, and whether the cold chain broke
# tms_shipments is one row per ORDER, so every line on the same order
# repeats the same shipment info — that repetition is expected, not a bug.
#
# Why: order line is the smallest grain all 4 source systems share, so it's
# the only level everything can be joined onto correctly without duplicating
# or losing rows. Two true/false columns (is_full_delivery, is_on_time) are
# kept separate instead of one baked-in OTIF %, so Power BI can show both
# OTIF definitions side by side later, per the README's dashboard plan.
# ---------------------------------------------------------------------------

spark.sql(f"""
CREATE OR REPLACE TABLE {CATALOG}.gold.fact_delivery AS
SELECT
    o.order_id,
    o.line_no,
    o.item_code,
    o.ship_to_loc,
    o.source_dc,
    o.order_date,
    o.req_delivery_date,
    o.qty_cases_ordered,
    gi.qty_cases_confirmed,
    gi.goods_issue_ts,
    gi.delivery_doc,
    gi.handling_cost_myr,
    wp.pick_tasks,
    wp.had_short_pick,
    t.run_id,
    t.stop_seq,
    t.carrier,
    t.truck_reg,
    t.planned_departure_ts,
    t.actual_departure_ts,
    t.planned_arrival_ts,
    t.actual_arrival_ts,
    t.distance_km,
    t.freight_cost_myr,
    t.temp_excursion_flag,
    (gi.qty_cases_confirmed >= o.qty_cases_ordered) AS is_full_delivery,
    (to_date(gi.goods_issue_ts) <= o.req_delivery_date) AS is_on_time
FROM {CATALOG}.silver.sap_orders o
LEFT JOIN {CATALOG}.silver.sap_goods_issue gi
    ON o.order_id = gi.order_id AND o.line_no = gi.line_no AND o.item_code = gi.item_code
LEFT JOIN {CATALOG}.silver.wms_picks wp
    ON o.order_id = wp.order_id AND o.line_no = wp.line_no AND o.item_code = wp.item_code
LEFT JOIN {CATALOG}.silver.tms_shipments t
    ON o.order_id = t.order_id
""")
print(f"{CATALOG}.gold.fact_delivery created")
display(spark.table(f"{CATALOG}.gold.fact_delivery"))

# COMMAND ----------

# ---------------------------------------------------------------------------
# FACT 2 — fact_cost_to_serve, same grain as fact_delivery (order line).
#
# Objective: work out how much it really costs to deliver each case of
# each item.
#
# Business question: which items or restaurants cost more to serve than
# they should — where is HAVI quietly losing money on the service itself?
#
# Logic: handling_cost_myr is already at line grain (fine as-is), but
# freight_cost_myr is only recorded once per ORDER — the whole truck trip,
# not per item. So every line on that order currently shows the same full
# freight number, uncounted. Fix: split (allocate) that order's freight cost
# across its lines BY CASE COUNT SHARE — a line with 5 of the order's 20
# total cases gets 25% of that order's freight cost. Add that allocated
# share to handling cost to get a true cost per case.
#
# Why: Cost-to-Serve is HAVI's actual profit KPI — HAVI doesn't own the food,
# it sells the logistics service, so this is the number that tells HAVI (and
# McDonald's) whether serving a given item to a given restaurant is
# profitable or not. Case-count is the simplest allocation rule; a different
# rule (by weight, evenly per stop) would rank items differently — pick one
# and document it, which is what this comment is doing.
# ---------------------------------------------------------------------------

spark.sql(f"""
CREATE OR REPLACE TABLE {CATALOG}.gold.fact_cost_to_serve AS
WITH order_totals AS (
    SELECT order_id, SUM(qty_cases_confirmed) AS order_total_cases
    FROM {CATALOG}.gold.fact_delivery
    GROUP BY order_id
)
SELECT
    f.order_id,
    f.line_no,
    f.item_code,
    f.ship_to_loc,
    f.qty_cases_confirmed,
    f.handling_cost_myr,
    f.freight_cost_myr AS order_freight_cost_myr,
    ROUND(f.freight_cost_myr * f.qty_cases_confirmed / NULLIF(ot.order_total_cases, 0), 2)
        AS freight_cost_allocated_myr,
    ROUND(f.handling_cost_myr
          + f.freight_cost_myr * f.qty_cases_confirmed / NULLIF(ot.order_total_cases, 0), 2)
        AS total_cost_myr,
    ROUND((f.handling_cost_myr
          + f.freight_cost_myr * f.qty_cases_confirmed / NULLIF(ot.order_total_cases, 0))
          / NULLIF(f.qty_cases_confirmed, 0), 2)
        AS cost_per_case_myr
FROM {CATALOG}.gold.fact_delivery f
JOIN order_totals ot ON f.order_id = ot.order_id
""")
print(f"{CATALOG}.gold.fact_cost_to_serve created")
display(spark.table(f"{CATALOG}.gold.fact_cost_to_serve"))

# COMMAND ----------

# ---------------------------------------------------------------------------
# FACT 3 — fact_sourcing, grain = one row per PO line.
#
# Objective: track whether suppliers deliver what the DC ordered from them,
# on time.
#
# Business question: are HAVI's suppliers giving the DC what it ordered,
# when it needs it?
#
# Logic: same shape as fact_delivery, just one step further upstream —
# sap_purchase_orders (what the DC asked a supplier for) joined to
# sap_goods_receipt (what the DC actually received). Same is_full_receipt /
# is_on_time_receipt pattern as fact_delivery's is_full_delivery / is_on_time.
#
# Why: if a restaurant gets a short or late delivery, the real cause might
# not be HAVI's own warehouse or truck at all — it could be a supplier that
# under-shipped or arrived late to the DC in the first place. This table is
# what lets someone check upstream before blaming the wrong step.
# ---------------------------------------------------------------------------

spark.sql(f"""
CREATE OR REPLACE TABLE {CATALOG}.gold.fact_sourcing AS
SELECT
    po.po_id,
    po.line_no,
    po.item_code,
    po.supplier_code,
    po.dest_loc,
    po.po_date,
    po.expected_receipt_date,
    po.qty_cases_ordered,
    gr.qty_cases_received,
    gr.receipt_ts,
    gr.reject_reason,
    (gr.qty_cases_received >= po.qty_cases_ordered) AS is_full_receipt,
    (to_date(gr.receipt_ts) <= po.expected_receipt_date) AS is_on_time_receipt
FROM {CATALOG}.silver.sap_purchase_orders po
LEFT JOIN {CATALOG}.silver.sap_goods_receipt gr
    ON po.po_id = gr.po_id AND po.line_no = gr.line_no AND po.item_code = gr.item_code
""")
print(f"{CATALOG}.gold.fact_sourcing created")
display(spark.table(f"{CATALOG}.gold.fact_sourcing"))

# COMMAND ----------

# ---------------------------------------------------------------------------
# FACT 4 — fact_forecast_accuracy, grain = item x restaurant x day.
#
# Objective: compare what demand planning predicted against what restaurants
# actually ordered.
#
# Business question: is the forecast over-predicting or under-predicting
# any item, and by how much?
#
# Logic: join dp_forecast (a row for EVERY item x restaurant x day, most with
# zero actual demand) to actual demand summed from sap_orders. Rows with zero
# actual demand are kept, not filtered out (LEFT JOIN + COALESCE to 0).
#
# Why: keeping the zero-demand rows matters — throwing them away would hide
# a forecast that's consistently a little too high on an item nobody
# ordered, which is exactly the kind of quiet bias worth catching. Whether
# to exclude zero-actual rows from a MAPE calculation (dividing by zero
# breaks it) is left as a decision for the Power BI measure, not decided
# here, since that's the actual exercise this table is meant to support.
# ---------------------------------------------------------------------------

spark.sql(f"""
CREATE OR REPLACE TABLE {CATALOG}.gold.fact_forecast_accuracy AS
WITH actual_demand AS (
    SELECT item_code, ship_to_loc, order_date AS demand_date,
           SUM(qty_cases_ordered) AS actual_cases
    FROM {CATALOG}.silver.sap_orders
    GROUP BY item_code, ship_to_loc, order_date
)
SELECT
    f.forecast_date,
    f.item_code,
    f.ship_to_loc,
    f.forecast_cases,
    COALESCE(a.actual_cases, 0) AS actual_cases,
    COALESCE(a.actual_cases, 0) - f.forecast_cases AS forecast_error
FROM {CATALOG}.silver.dp_forecast f
LEFT JOIN actual_demand a
    ON f.item_code = a.item_code
   AND f.ship_to_loc = a.ship_to_loc
   AND f.forecast_date = a.demand_date
""")
print(f"{CATALOG}.gold.fact_forecast_accuracy created")
display(spark.table(f"{CATALOG}.gold.fact_forecast_accuracy"))

# COMMAND ----------

# ---------------------------------------------------------------------------
# FACT 5 — fact_waste, grain = one row per waste event.
#
# Objective: measure how much product gets thrown away, and why.
#
# Business question: which items get wasted the most, and is that waste
# avoidable (expired before use) or not (a cold-chain failure in transit)?
#
# Logic: sap_waste only has rows for lines that actually generated waste —
# most order lines have none. Join in qty_cases_confirmed from
# sap_goods_issue for that same line, as the denominator for waste %
# (waste cases / cases delivered), computed later in Power BI, per item.
#
# Why: a raw waste count means nothing without knowing the volume it came
# from — 10 wasted cases is a big problem for a low-volume item and nothing
# for a high-volume one, so the denominator has to travel with the fact.
# Waste is also a direct cost (every wasted case was already paid to handle
# and ship), and PACK-CLAM-BM's null shelf life means that one item's waste
# ranking can't be sanity-checked against an expected shelf life at all.
# ---------------------------------------------------------------------------

spark.sql(f"""
CREATE OR REPLACE TABLE {CATALOG}.gold.fact_waste AS
SELECT
    w.waste_id,
    w.order_id,
    w.line_no,
    w.item_code,
    w.ship_to_loc,
    w.qty_cases AS qty_cases_wasted,
    w.reason,
    w.disposition_date,
    gi.qty_cases_confirmed AS qty_cases_delivered
FROM {CATALOG}.silver.sap_waste w
LEFT JOIN {CATALOG}.silver.sap_goods_issue gi
    ON w.order_id = gi.order_id AND w.line_no = gi.line_no AND w.item_code = gi.item_code
""")
print(f"{CATALOG}.gold.fact_waste created")
display(spark.table(f"{CATALOG}.gold.fact_waste"))

# COMMAND ----------

# ---------------------------------------------------------------------------
# Sanity check — row counts for every Gold table.
# ---------------------------------------------------------------------------

GOLD_TABLES = [
    "dim_item", "dim_location", "dim_supplier", "dim_date",
    "fact_delivery", "fact_cost_to_serve", "fact_sourcing",
    "fact_forecast_accuracy", "fact_waste",
]

for name in GOLD_TABLES:
    n = spark.table(f"{CATALOG}.gold.{name}").count()
    print(f"{name}: {n}")
