"""
Generates a small HAVI-style supply chain dataset as parquet files.

The point of the layout is to mirror how data actually sits in an enterprise:
master data comes from SAP, and the same order is recorded three times at three
different grains (SAP -> warehouse system -> transport system). Joining those is
the whole job.

Run:  .venv/Scripts/python.exe sandbox/generate_data.py
"""

import numpy as np
import pandas as pd
from pathlib import Path

rng = np.random.default_rng(42)
OUT = Path(__file__).parent / "data"
OUT.mkdir(exist_ok=True)

START = pd.Timestamp("2026-05-01")
DAYS = 60

# ---------------------------------------------------------------- master data
# Lives in SAP. Changes rarely. Everything else joins to these keys.

items = pd.DataFrame([
    # code,              description,               zone,     units/case, shelf life
    ("BEEF-4OZ",         "Beef Patty 4oz",          "FROZEN",  40,  180),
    ("BEEF-2OZ",         "Beef Patty 2oz",          "FROZEN",  80,  180),
    ("CHKN-FIL",         "Chicken Fillet Breaded",  "FROZEN",  48,  270),
    ("FRIES-REG",        "Shoestring Fries 2.5kg",  "FROZEN",  12,  365),
    ("NUGGET-6",         "Chicken Nugget 6pc",      "FROZEN",  60,  270),
    ("BUN-SESAME",       "Sesame Seed Bun",         "AMBIENT", 72,   14),
    ("BUN-PLAIN",        "Plain Bun",               "AMBIENT", 72,   14),
    ("LETTUCE-SHR",      "Shredded Lettuce 2kg",    "CHILL",   6,     5),
    ("TOMATO-SLC",       "Sliced Tomato 2kg",       "CHILL",   6,     4),
    ("CHEESE-SLC",       "Cheese Slice",            "CHILL",  200,   45),
    ("KETCHUP-SCH",      "Ketchup Sachet",          "AMBIENT",1000,  540),
    ("COKE-SYR",         "Cola Syrup 10L",          "AMBIENT",  2,  180),
    ("COFFEE-BEAN",      "Coffee Bean 1kg",         "AMBIENT", 10,  365),
    ("ICE-CREAM-MX",     "Ice Cream Mix 10L",       "CHILL",    2,   21),
    ("PACK-CLAM-BM",     "Clamshell Big Mac",       "AMBIENT",500, 1095),
], columns=["item_code", "item_desc", "temp_zone", "units_per_case", "shelf_life_days"])

# Deliberate data quality problem #1: a missing shelf life.
# FEFO logic and waste reporting silently break on this item.
items.loc[items.item_code == "PACK-CLAM-BM", "shelf_life_days"] = np.nan

# Suppliers: the SOURCE side of master data (who sells it, not who buys it —
# dim_sourcing is the other direction, DC to restaurant). Each item has
# exactly one primary supplier, same as a real MM material master.
suppliers = pd.DataFrame([
    ("SUP-PROTEIN",   "Ternak Protein Sdn Bhd", "PROTEIN",    5),
    ("SUP-BAKERY",    "Roti Emas Bakeries",     "BAKERY",     3),
    ("SUP-PRODUCE",   "Cameron Valley Produce", "PRODUCE",    2),
    ("SUP-DAIRY",     "Segar Dairy Co",         "DAIRY",      4),
    ("SUP-BEVERAGE",  "Sejuk Beverages",        "BEVERAGE",   6),
    ("SUP-PACKAGING", "KotakPak Packaging",     "PACKAGING", 10),
], columns=["supplier_code", "supplier_name", "category", "lead_time_days"])

item_supplier = {
    "BEEF-4OZ": "SUP-PROTEIN", "BEEF-2OZ": "SUP-PROTEIN",
    "CHKN-FIL": "SUP-PROTEIN", "NUGGET-6": "SUP-PROTEIN",
    "BUN-SESAME": "SUP-BAKERY", "BUN-PLAIN": "SUP-BAKERY",
    "FRIES-REG": "SUP-PRODUCE", "LETTUCE-SHR": "SUP-PRODUCE", "TOMATO-SLC": "SUP-PRODUCE",
    "CHEESE-SLC": "SUP-DAIRY", "ICE-CREAM-MX": "SUP-DAIRY",
    "KETCHUP-SCH": "SUP-BEVERAGE", "COKE-SYR": "SUP-BEVERAGE", "COFFEE-BEAN": "SUP-BEVERAGE",
    "PACK-CLAM-BM": "SUP-PACKAGING",
}
items["supplier_code"] = items.item_code.map(item_supplier)

locations = pd.DataFrame([
    ("DC-SHAHALAM", "DC Shah Alam",           "DC",         "Selangor",     "MULTI"),
    ("R-KLCC",      "McDonald's KLCC",        "RESTAURANT", "Kuala Lumpur", "MULTI"),
    ("R-BUKITBIN",  "McDonald's Bukit Bintang","RESTAURANT","Kuala Lumpur", "MULTI"),
    ("R-BANGSAR",   "McDonald's Bangsar",     "RESTAURANT", "Kuala Lumpur", "MULTI"),
    ("R-MIDVALLEY", "McDonald's Mid Valley",  "RESTAURANT", "Kuala Lumpur", "MULTI"),
    ("R-SETAPAK",   "McDonald's Setapak",     "RESTAURANT", "Kuala Lumpur", "MULTI"),
    ("R-SUBANG",    "McDonald's Subang Jaya", "RESTAURANT", "Selangor",     "MULTI"),
    ("R-SHAHALAM",  "McDonald's Shah Alam",   "RESTAURANT", "Selangor",     "MULTI"),
    ("R-KLIA",      "McDonald's KLIA",        "RESTAURANT", "Selangor",     "MULTI"),
    ("R-PUCHONG",   "McDonald's Puchong",     "RESTAURANT", "Selangor",     "MULTI"),
    ("R-KAJANG",    "McDonald's Kajang",      "RESTAURANT", "Selangor",     "MULTI"),
    ("R-SEREMBAN",  "McDonald's Seremban",    "RESTAURANT", "Negeri Sembilan","MULTI"),
    ("R-MELAKA",    "McDonald's Melaka Raya", "RESTAURANT", "Melaka",       "MULTI"),
], columns=["loc_code", "loc_name", "loc_type", "state", "temp_capability"])

restaurants = locations[locations.loc_type == "RESTAURANT"].loc_code.tolist()

# Which DC serves which restaurant, and how long it takes. Also master data —
# this is what replenishment logic reads to decide when to cut an order.
sourcing = pd.DataFrame({
    "loc_code": restaurants,
    "source_dc": "DC-SHAHALAM",
    "lead_time_days": [1, 1, 1, 1, 1, 1, 1, 2, 1, 1, 2, 2],
    "delivery_days": ["MON,WED,FRI"] * 6 + ["TUE,THU,SAT"] * 6,
})

customers = pd.DataFrame([
    ("CUST-MCD-MY", "McDonald's Malaysia Sdn Bhd", "QSR", "NET30"),
], columns=["customer_code", "customer_name", "segment", "payment_terms"])

# Nightly batch ETL lands rows in the warehouse after a lag, not instantly. A
# run at cutoff_hour picks up everything before that cutoff; later events wait
# for the next cycle. rerun_prob adds an occasional full-day slip (a failed
# batch that reran late).
def batch_load_ts(event_ts, cutoff_hour=2, rerun_prob=0.04):
    event_ts = pd.Timestamp(event_ts)
    cutoff = event_ts.normalize() + pd.Timedelta(hours=cutoff_hour)
    if event_ts >= cutoff:
        cutoff += pd.Timedelta(days=1)
    load_ts = cutoff + pd.Timedelta(minutes=int(rng.integers(5, 45)))
    if rng.random() < rerun_prob:
        load_ts += pd.Timedelta(days=1)
    return load_ts

# --------------------------------------------------------------- transactions
# Orders: SAP grain. One row per order line. This is the "what was asked for".

order_rows = []
order_seq = 4400000
for day in range(DAYS):
    order_date = START + pd.Timedelta(days=day)
    for loc in restaurants:
        # not every restaurant orders every day
        if rng.random() > 0.45:
            continue
        lead = int(sourcing.loc[sourcing.loc_code == loc, "lead_time_days"].iloc[0])
        req_date = order_date + pd.Timedelta(days=lead)
        order_seq += 1
        order_id = f"SO{order_seq}"
        # each order covers a handful of items
        picked_items = rng.choice(items.item_code, size=rng.integers(4, 9), replace=False)
        for line_no, item in enumerate(picked_items, start=1):
            base = {"FROZEN": 14, "CHILL": 9, "AMBIENT": 6}[
                items.loc[items.item_code == item, "temp_zone"].iloc[0]
            ]
            # weekend uplift — restaurants sell more, so they order more
            dow_factor = 1.35 if order_date.dayofweek in (4, 5) else 1.0
            qty = max(1, int(rng.normal(base * dow_factor, base * 0.3)))
            order_rows.append({
                "order_id": order_id,
                "line_no": line_no,
                "order_date": order_date,
                "req_delivery_date": req_date,
                "customer_code": "CUST-MCD-MY",
                "ship_to_loc": loc,
                "source_dc": "DC-SHAHALAM",
                "item_code": item,
                "qty_cases_ordered": qty,
            })

sap_orders = pd.DataFrame(order_rows)
sap_orders["dw_load_ts"] = sap_orders["order_date"].apply(batch_load_ts)

# Demand plan: PLAN bucket. Forecast made 7 days ahead of the day it's
# predicting, at the same item x restaurant x day grain as actual demand --
# including days nothing was ordered, so a forecast can be wrong in both
# directions. NUGGET-6 carries a persistent upward bias (planners hedge on
# a promoted item); everything else is unbiased noise around the actual.
# Bias and error are different problems — this makes that concrete.
FORECAST_LEAD_DAYS = 7
FORECAST_BIAS_ITEM = "NUGGET-6"

actual_map = (
    sap_orders.groupby(["item_code", "ship_to_loc", "order_date"])["qty_cases_ordered"]
    .sum()
    .to_dict()
)

forecast_rows = []
for day in range(DAYS):
    forecast_date = START + pd.Timedelta(days=day)
    created_ts = forecast_date - pd.Timedelta(days=FORECAST_LEAD_DAYS)
    for loc in restaurants:
        for item in items.item_code:
            actual_val = actual_map.get((item, loc, forecast_date), 0)
            bias = 1.25 if item == FORECAST_BIAS_ITEM else 1.0
            if actual_val > 0:
                forecast_val = max(0, int(round(actual_val * float(rng.normal(bias, 0.25)))))
            elif item == FORECAST_BIAS_ITEM and rng.random() < 0.20:
                forecast_val = int(rng.integers(2, 6))
            elif rng.random() < 0.08:
                forecast_val = int(rng.integers(1, 4))
            else:
                forecast_val = 0

            forecast_rows.append({
                "forecast_date": forecast_date,
                "item_code": item,
                "ship_to_loc": loc,
                "forecast_cases": forecast_val,
                "forecast_created_ts": created_ts,
            })

dp_forecast = pd.DataFrame(forecast_rows)
dp_forecast["dw_load_ts"] = dp_forecast["forecast_created_ts"].apply(batch_load_ts)

# Purchase orders: SOURCE bucket, SAP grain, one row per PO line. The DC
# orders from suppliers on a weekly cycle, sized against what it actually
# ships out downstream — the inbound half of the chain, previously missing
# entirely (the DC received stock from nowhere).
PO_CYCLE_DAYS = 7
avg_daily_demand = (sap_orders.groupby("item_code")["qty_cases_ordered"].sum() / DAYS).to_dict()

po_rows = []
po_seq = 500000
for cycle_start in range(0, DAYS, PO_CYCLE_DAYS):
    po_date = START + pd.Timedelta(days=cycle_start)
    for sup in suppliers.itertuples():
        sup_items = [i for i, s in item_supplier.items() if s == sup.supplier_code]
        po_seq += 1
        po_id = f"PO{po_seq}"
        for line_no, item in enumerate(sup_items, start=1):
            weekly_demand = avg_daily_demand.get(item, 1) * PO_CYCLE_DAYS
            qty = max(1, int(rng.normal(weekly_demand * 1.15, weekly_demand * 0.2 + 1)))
            po_rows.append({
                "po_id": po_id,
                "line_no": line_no,
                "po_date": po_date,
                "supplier_code": sup.supplier_code,
                "item_code": item,
                "dest_loc": "DC-SHAHALAM",
                "qty_cases_ordered": qty,
                "expected_receipt_date": po_date + pd.Timedelta(days=int(sup.lead_time_days)),
            })

sap_purchase_orders = pd.DataFrame(po_rows)
sap_purchase_orders["dw_load_ts"] = sap_purchase_orders["po_date"].apply(batch_load_ts)

# Goods receipt: what the DC actually received against each PO line. Some
# receipts are short or rejected, and suppliers aren't always on time either
# — the inbound mirror of a short pick and a late truck.
receipt_reasons = ["SHORT_SHIP", "QUALITY_HOLD", "DAMAGED_IN_TRANSIT", "WRONG_ITEM"]
gr_rows = []
gr_seq = 600000
for r in sap_purchase_orders.itertuples():
    if rng.random() < 0.07:
        received = max(0, r.qty_cases_ordered - int(rng.integers(1, 5)))
        reason = rng.choice(receipt_reasons)
    else:
        received = r.qty_cases_ordered
        reason = None

    delay_days = int(rng.integers(1, 4)) if rng.random() < 0.15 else 0
    receipt_ts = (pd.Timestamp(r.expected_receipt_date) + pd.Timedelta(days=delay_days)
                  + pd.Timedelta(hours=float(rng.uniform(6, 14))))

    gr_seq += 1
    gr_rows.append({
        "gr_id": f"GR{gr_seq}",
        "po_id": r.po_id,
        "line_no": r.line_no,
        "item_code": r.item_code,
        "qty_cases_received": received,
        "reject_reason": reason,
        "receipt_ts": receipt_ts,
    })

sap_goods_receipt = pd.DataFrame(gr_rows)
sap_goods_receipt["dw_load_ts"] = sap_goods_receipt["receipt_ts"].apply(batch_load_ts)

# Warehouse system: finer grain. One row per pick task, and a big line can
# take more than one task (a second bin, a second pallet) — SAP only ever
# sees the line-level total. This is the "what was actually picked, and by
# whom, out of which bin".

pickers = ["Ahmad", "Siti", "Rajesh", "Wei Ming", "Nurul", "Kumar"]
# DC handling cost: what it costs to move a case through the warehouse, not
# what the case is worth. Frozen costs more to handle (PPE, slower movement)
# than ambient. This is the missing half of Cost-to-Serve -- freight_cost_myr
# is the other half.
DC_HANDLING_RATE_MYR_PER_CASE = {"FROZEN": 2.20, "CHILL": 1.80, "AMBIENT": 1.10}
wms_rows = []
pick_task_seq = 900000
for r in sap_orders.itertuples():
    zone = items.loc[items.item_code == r.item_code, "temp_zone"].iloc[0]
    # short picks happen — more often on chill (short shelf life, less buffer)
    short_prob = {"FROZEN": 0.04, "CHILL": 0.11, "AMBIENT": 0.03}[zone]
    if rng.random() < short_prob:
        total_picked = max(0, r.qty_cases_ordered - int(rng.integers(1, 4)))
        reason = rng.choice(["STOCK_OUT", "DAMAGE", "EXPIRED", "NOT_FOUND"])
    else:
        total_picked = r.qty_cases_ordered
        reason = None

    # bigger lines more often need a second (rarely a third) bin
    split_prob = 0.28 if r.qty_cases_ordered >= 8 else 0.08
    n_tasks = 1
    if r.qty_cases_ordered >= 3 and rng.random() < split_prob:
        n_tasks = 3 if (r.qty_cases_ordered >= 16 and rng.random() < 0.25) else 2
    n_tasks = max(1, min(n_tasks, total_picked)) if total_picked > 0 else 1

    base_qty, remainder = divmod(total_picked, n_tasks)
    qty_splits = [base_qty + (1 if k < remainder else 0) for k in range(n_tasks)]
    rng.shuffle(qty_splits)
    short_task = int(rng.integers(0, n_tasks)) if reason else None

    task_start = (pd.Timestamp(r.req_delivery_date)
                  - pd.Timedelta(days=1)
                  + pd.Timedelta(hours=22, minutes=int(rng.integers(0, 180))))

    for k in range(n_tasks):
        if k > 0:
            task_start = task_start + pd.Timedelta(minutes=int(rng.integers(2, 15)))
        duration_s = int(rng.gamma(shape=3, scale=40)) + 20
        task_end = task_start + pd.Timedelta(seconds=duration_s)

        pick_task_seq += 1
        wms_rows.append({
            "pick_task_id": f"PT{pick_task_seq}",
            "order_id": r.order_id,
            "line_no": r.line_no,
            "item_code": r.item_code,
            "bin_location": f"{zone[0]}-{rng.integers(1,20):02d}-{rng.integers(1,40):02d}",
            "pallet_id": f"PLT{rng.integers(10000, 99999)}",
            "picker_name": rng.choice(pickers),
            "pick_start_ts": task_start,
            "pick_end_ts": task_end,
            "qty_cases_picked": qty_splits[k],
            "short_pick_reason": reason if k == short_task else None,
            "scan_retries": int(rng.poisson(0.3)),
            "handling_cost_myr": round(qty_splits[k] * DC_HANDLING_RATE_MYR_PER_CASE[zone]
                                        * float(rng.uniform(0.9, 1.1)), 2),
            "dw_load_ts": batch_load_ts(task_end),
        })
        task_start = task_end

wms_picks = pd.DataFrame(wms_rows)

# Transport system: multi-drop truck runs. One truck (run_id) visits several
# restaurants in the same state on the same delivery day, in sequence
# (stop_seq) — so a late first stop, or a reefer failure, carries into every
# later stop on that run. Still one row per order (the grain SAP and the DW
# join on); run_id/stop_seq is what makes the route itself queryable.

ship_keys = (
    sap_orders[["order_id", "ship_to_loc", "req_delivery_date"]]
    .drop_duplicates()
    .merge(locations[["loc_code", "state"]], left_on="ship_to_loc", right_on="loc_code")
)
carriers = ["KontenaLink", "PosLaju Freight", "Selangor Cold Haul"]
tms_rows = []
run_seq = 700000
shp_seq = 800000

for (req_date, state), grp in ship_keys.groupby(["req_delivery_date", "state"]):
    stops = grp.iloc[rng.permutation(len(grp))].to_dict("records")
    i = 0
    while i < len(stops):
        size = int(rng.choice([1, 2, 3], p=[0.65, 0.25, 0.10]))
        size = min(size, len(stops) - i)
        run_stops = stops[i:i + size]
        i += size

        run_seq += 1
        carrier = rng.choice(carriers)
        truck_reg = f"W{rng.integers(1000,9999)}{rng.choice(list('ABCDEFG'))}"

        planned_dep = pd.Timestamp(req_date) + pd.Timedelta(hours=5, minutes=int(rng.integers(0, 60)))
        # leaving the DC late delays every stop on the run
        dep_delay_h = float(rng.gamma(shape=2, scale=0.6)) if rng.random() < 0.15 else 0.0
        actual_dep = planned_dep + pd.Timedelta(hours=dep_delay_h)

        cum_planned, cum_actual, cum_distance = planned_dep, actual_dep, 0.0
        run_temp_excursion = False

        for seq, stop in enumerate(run_stops, start=1):
            leg_km = round(float(rng.uniform(12, 55)), 1)
            cum_distance += leg_km
            leg_hours = leg_km / float(rng.uniform(28, 45))

            planned_arr = cum_planned + pd.Timedelta(hours=leg_hours)
            # most legs are fine; some are late, a few badly so
            leg_delay_h = float(rng.gamma(shape=2, scale=0.5)) if rng.random() < 0.12 else 0.0
            if rng.random() < 0.015:
                leg_delay_h += float(rng.uniform(3, 8))  # breakdown / major traffic
            actual_arr = cum_actual + pd.Timedelta(hours=leg_hours + leg_delay_h)

            # once the reefer fails on a run, every later stop is compromised too
            if not run_temp_excursion:
                run_temp_excursion = bool(rng.random() < 0.03)

            shp_seq += 1
            tms_rows.append({
                "shipment_id": f"SHP{shp_seq}",
                "run_id": f"RUN{run_seq}",
                "stop_seq": seq,
                "order_id": stop["order_id"],
                "ship_to_loc": stop["ship_to_loc"],
                "carrier": carrier,
                "truck_reg": truck_reg,
                "planned_departure_ts": planned_dep,
                "actual_departure_ts": actual_dep,
                "planned_arrival_ts": planned_arr,
                "actual_arrival_ts": actual_arr,
                "distance_km": round(cum_distance, 1),
                "freight_cost_myr": round(float(rng.uniform(35, 260)) * (0.7 if len(run_stops) > 1 else 1.0), 2),
                # cold chain: reefer temperature breach during transit
                "temp_excursion_flag": run_temp_excursion,
                "dw_load_ts": batch_load_ts(actual_arr),
            })

            unload_h = float(rng.uniform(0.2, 0.5))
            cum_planned = planned_arr + pd.Timedelta(hours=unload_h)
            cum_actual = actual_arr + pd.Timedelta(hours=unload_h)

tms_shipments = pd.DataFrame(tms_rows)

# SAP goods issue: what flows BACK UP into SAP. Note the grain — it is the
# confirmed quantity and a delivery timestamp. None of the bin/picker/scan
# detail comes with it. This is why "why was it late" needs the other systems.

goods_issue = (
    wms_picks.groupby(["order_id", "line_no", "item_code"], as_index=False)
    .agg(qty_cases_confirmed=("qty_cases_picked", "sum"),
         handling_cost_myr=("handling_cost_myr", "sum"))
    .merge(tms_shipments[["order_id", "actual_arrival_ts"]], on="order_id", how="left")
    .rename(columns={"actual_arrival_ts": "goods_issue_ts"})
)
goods_issue["delivery_doc"] = ["DN" + str(7000000 + i) for i in range(len(goods_issue))]
goods_issue["dw_load_ts"] = goods_issue["goods_issue_ts"].apply(batch_load_ts)

# Waste / write-off: RETURN bucket. What gets scrapped after delivery —
# expired before use, or a cold-chain write-off after a temperature
# excursion. This is what "Waste %" is computed from; it was previously
# unmeasurable even though the null-shelf-life bug below is designed to
# silently break waste logic — PACK-CLAM-BM still generates real waste rows
# here, there's just no shelf life to explain or predict them with.
delivered = (
    goods_issue[["order_id", "line_no", "item_code", "qty_cases_confirmed", "goods_issue_ts"]]
    .merge(sap_orders[["order_id", "line_no", "ship_to_loc"]], on=["order_id", "line_no"])
    .merge(tms_shipments[["order_id", "temp_excursion_flag"]], on="order_id", how="left")
    .merge(items[["item_code", "temp_zone", "shelf_life_days"]], on="item_code", how="left")
)

waste_rows = []
waste_seq = 300000
for r in delivered.itertuples():
    if r.qty_cases_confirmed <= 0 or pd.isna(r.goods_issue_ts):
        continue

    if r.temp_excursion_flag and r.temp_zone in ("FROZEN", "CHILL") and rng.random() < 0.85:
        waste_seq += 1
        waste_rows.append({
            "waste_id": f"WO{waste_seq}",
            "order_id": r.order_id,
            "line_no": r.line_no,
            "item_code": r.item_code,
            "ship_to_loc": r.ship_to_loc,
            "qty_cases": r.qty_cases_confirmed,
            "reason": "TEMP_EXCURSION_WRITEOFF",
            "disposition_date": pd.Timestamp(r.goods_issue_ts).normalize(),
        })
        continue

    if pd.isna(r.shelf_life_days):
        expiry_prob, waste_window = 0.05, 10
    else:
        expiry_prob = float(np.clip(0.12 - r.shelf_life_days * 0.002, 0.01, 0.12))
        waste_window = max(2, min(int(r.shelf_life_days), 10))

    if rng.random() < expiry_prob:
        waste_seq += 1
        waste_rows.append({
            "waste_id": f"WO{waste_seq}",
            "order_id": r.order_id,
            "line_no": r.line_no,
            "item_code": r.item_code,
            "ship_to_loc": r.ship_to_loc,
            "qty_cases": max(1, int(round(r.qty_cases_confirmed * float(rng.uniform(0.05, 0.3))))),
            "reason": "EXPIRED_UNSOLD",
            "disposition_date": pd.Timestamp(r.goods_issue_ts).normalize() + pd.Timedelta(days=int(rng.integers(1, waste_window))),
        })

sap_waste = pd.DataFrame(waste_rows)
sap_waste["dw_load_ts"] = sap_waste["disposition_date"].apply(batch_load_ts)

# Deliberate data quality problem #2: master data drift.
# The warehouse system's local copy of the item master has a stale units/case
# for one item. Joining the two copies is how you'd catch it.
wms_item_master = items[["item_code", "item_desc", "units_per_case", "temp_zone"]].copy()
wms_item_master.loc[wms_item_master.item_code == "CHKN-FIL", "units_per_case"] = 36
wms_item_master["last_sync_ts"] = pd.Timestamp("2026-04-18 02:00:00")

# SAP master data has its own history: FRIES-REG's case pack changed mid-window
# (a supplier repack, 10 -> 12 per case, effective 2026-06-01). dim_item is
# therefore an SCD Type 2 table — a naive join on item_code alone hits both
# versions; the correct join brackets order_date between valid_from/valid_to.
FRIES_REPACK_DATE = pd.Timestamp("2026-06-01")
dim_item_rows = []
for row in items.itertuples(index=False):
    base = row._asdict()
    if row.item_code == "FRIES-REG":
        dim_item_rows.append({**base, "units_per_case": 10,
                               "valid_from": pd.Timestamp("2020-01-01"),
                               "valid_to": FRIES_REPACK_DATE, "is_current": False})
        dim_item_rows.append({**base,
                               "valid_from": FRIES_REPACK_DATE,
                               "valid_to": pd.NaT, "is_current": True})
    else:
        dim_item_rows.append({**base,
                               "valid_from": pd.Timestamp("2020-01-01"),
                               "valid_to": pd.NaT, "is_current": True})
dim_item = pd.DataFrame(dim_item_rows)

# ------------------------------------------------------------------- write out
tables = {
    # master data (SAP is the source of truth)
    "dim_item": dim_item,
    "dim_location": locations,
    "dim_customer": customers,
    "dim_sourcing": sourcing,
    "dim_supplier": suppliers,
    # master data as the warehouse system sees it — a drifted local copy
    "wms_item_master": wms_item_master,
    # transactions, by source system
    "sap_orders": sap_orders,
    "sap_goods_issue": goods_issue,
    "wms_picks": wms_picks,
    "tms_shipments": tms_shipments,
    "dp_forecast": dp_forecast,
    "sap_purchase_orders": sap_purchase_orders,
    "sap_goods_receipt": sap_goods_receipt,
    "sap_waste": sap_waste,
}

for name, df in tables.items():
    path = OUT / f"{name}.parquet"
    df.to_parquet(path, index=False, coerce_timestamps="us", allow_truncated_timestamps=True)
    print(f"{name:20s} {len(df):>6,} rows  ->  {path.name}")
