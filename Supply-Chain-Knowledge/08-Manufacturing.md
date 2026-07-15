# Manufacturing

## Overview

Manufacturing is where raw materials and packaging turn into the finished product that ends up on a restaurant's back dock or a store shelf. In a QSR (quick-service restaurant) supply chain like McDonald's, "manufacturing" mostly means making food and drinks: bun bakeries, meat processing plants, sauce lines, drink syrup mixing, and packaging. Much of this work isn't done by the brand itself. It's done by co-manufacturers (co-packers) under contract, following the brand's exact recipe and rules.

For a Solution Analyst, Manufacturing sits just before Distribution. It answers one key question: can we actually make what Demand Planning says we need, on time, at the right quality, without wasting money? You probably won't set up a full MES (Manufacturing Execution System — the software that runs the plant floor) yourself. But you will constantly work with the data that moves between plant systems and the planning/ERP layer: production orders, BOMs (bills of material), routings, yield, and capacity.

## Why this matters

If manufacturing can't produce reliably, every step after it feels the pain. A missed production run at a bun bakery doesn't just cause a shortage. It triggers rushed freight shipments, decisions about swapping items, and possible stockouts at stores — all within hours, because QSR runs on very little safety stock. Understanding manufacturing limits (capacity, changeover time, shelf life) is what lets an analyst explain "why the plan said X but the plant made Y," instead of just passing numbers between systems.

## Business problem being solved

Manufacturing planning answers one question: **how do we turn a demand forecast into a real, doable production schedule that meets food safety rules, uses materials we actually have, and doesn't cost too much?**

This is harder than it sounds:
- Demand is a forecast, not a promise, but manufacturing commits real capacity and real materials against it weeks ahead.
- Plants have limited production lines, limited labor shifts, and limited time to switch between products.
- Co-manufacturers have other customers too. You're often not their only client.
- Food has a shelf-life clock that starts the moment production ends. That limits how far ahead you can build stock.

## Business objectives

- **Service level**: make enough of the right product, in the right pack size, to avoid shortages later.
- **Cost efficiency**: keep changeover costs, overtime, rushed freight, and waste as low as possible.
- **Quality and food safety**: every batch must pass HACCP (Hazard Analysis Critical Control Points — the food safety checklist for spotting and controlling risks) checks and brand standards before it moves to inventory.
- **Capacity use**: keep expensive lines running well, without promising more output than the plant can actually deliver.
- **Cash discipline**: don't overproduce and lock up cash in inventory that's close to its expiration date.

## Where this fits in the end-to-end supply chain

Manufacturing sits between Supply Planning and Warehouse Operations/Distribution. Demand Planning creates a forecast. Supply Planning turns that into a supply plan with planned orders. Manufacturing then uses MPS (Master Production Scheduling — the mid-term plan for what to make and when) and daily plant scheduling to turn those orders into a real production schedule. Finished goods then move into the DC (Warehouse Operations) and out through Transportation to restaurants or stores.

```mermaid
flowchart LR
    A[Demand Planning<br/>Forecast] --> B[Supply Planning<br/>Planned Orders]
    B --> C[Master Production<br/>Scheduling MPS]
    C --> D[Plant Floor Scheduling<br/>/ Co-Manufacturer Schedule]
    D --> E[Production Execution<br/>MES / Plant Floor]
    E --> F[Quality Release<br/>HACCP / QA Hold]
    F --> G[Finished Goods<br/>Inventory]
    G --> H[Warehouse Operations<br/>DC Receiving]
    H --> I[Transportation<br/>Outbound to Restaurants]
```

## Stakeholders involved

- **Plant/Production Managers** — run the physical work on the schedule.
- **Master Production Schedulers** — turn the supply plan into a doable weekly/daily production schedule.
- **Co-Manufacturer Account Managers** — manage the relationship and capacity deals with outside plants.
- **Quality Assurance / Food Safety teams** — approve or hold batches based on HACCP and lab tests.
- **Procurement** — makes sure raw materials and packaging arrive in time (see [Procurement](07-Procurement.md)).
- **Supply Planners** — send the demand-driven order signal and work through capacity limits with the plan.
- **Solution Analysts / IT** — keep the master data (BOMs, routings, work centers) accurate and keep ERP, MES, and planning tools connected.
- **Finance** — tracks standard cost, cost differences, and overhead.

## Inputs

- Sales/demand forecast (from [Forecasting](03-Forecasting.md) and [Demand Planning](02-Demand-Planning.md))
- Supply plan / planned orders (from [Supply Planning](04-Supply-Planning.md))
- BOMs (bills of material) — the recipe listing ingredients and packaging needed for one unit of finished good
- Routings — the steps, machines, and standard times needed to make a product
- Raw material and packaging availability and lead times
- Plant capacity calendars (shift patterns, planned maintenance downtime)
- Quality specs and food safety rules
- Co-manufacturer capacity commitments and contracts

## Outputs

- Firm production orders in the ERP or MES
- Actual output amounts and yield results
- Batch/lot records for tracing product (key for recalls)
- Quality release or hold status
- Finished goods received into warehouse inventory
- Scrap, waste, and downtime reports
- Cost variance reports (actual cost vs. standard cost)

## Common terminology

| Term | Meaning |
|---|---|
| **MPS (Master Production Schedule)** | The medium-term plan of what to make and when, matching demand with what the plant can actually do. |
| **BOM (Bill of Material)** | The "recipe" — the list of raw materials, packaging, and amounts needed to make one unit of finished good. |
| **Routing** | The order of steps (mix, cook, fill, pack) and the machines/time needed. |
| **Work Center** | A specific line, machine, or resource with a set output rate (units/hour). |
| **Changeover** | The time and cost to switch a line from making one product to another (e.g., cleaning a sauce line between BBQ and Sweet & Sour). |
| **Make-to-Stock (MTS)** | Making product ahead of orders, based on a forecast — the main model for QSR staples like buns and patties. |
| **Make-to-Order (MTO)** | Making product only after an order is confirmed — more common for specialty or low-volume items. |
| **Co-Manufacturing / Co-Packing** | An outside plant makes the product following the brand's recipe and quality rules. |
| **Yield** | The share of usable finished product compared to the material used. Also used for "line yield" (good units vs. total units run). |
| **Scrap/Waste** | Material lost to trimming, rework, spoilage, or failed quality checks. |
| **HACCP** | Hazard Analysis Critical Control Points — the food safety system for finding and controlling risks in production. |
| **Batch/Lot Number** | A unique ID given to a production run, used to trace product and manage recalls. |
| **Code Date / Shelf Life** | The expiration or best-by date set at production. It drives FEFO (first-expired-first-out) picking later on. |
| **Capacity Utilization** | Actual output divided by the highest possible output over a period. |
| **OEE (Overall Equipment Effectiveness)** | A combined score of Availability x Performance x Quality — the standard plant-floor efficiency measure. |

## Important KPIs

- **Schedule Adherence / Plan Attainment** — % of the production schedule actually completed as planned.
- **OEE (Overall Equipment Effectiveness)** — availability, performance, and quality combined.
- **Yield %** — good output vs. material or expected input.
- **Scrap/Waste Rate** — % of material lost to bad product.
- **Changeover Time** — average minutes/hours lost per changeover.
- **First Pass Quality Rate** — % of batches passed without rework or hold.
- **Capacity Utilization %** — actual run hours vs. available hours.
- **On-Time Production Completion** — did the batch finish in time for the DC's delivery window?
- **Cost per Unit vs. Standard Cost** — cost differences tracked for Finance.
- **Days of Supply produced ahead of shelf-life risk** — balancing extra stock against expiration risk.

## Common business decisions

- **Make vs. buy (own plant vs. co-manufacturer)**: based on capacity limits, how much money can be invested, and specialty skills (e.g., a specialty sauce might be better made by a co-packer who already knows how).
- **Line allocation**: which products run on which line this week, and in what order, to cut changeover cost while still hitting due dates.
- **Build-ahead decisions**: making extra product ahead of a promotional spike (like a national limited-time McDonald's item) even though it ties up inventory and uses up shelf life sooner.
- **Substitution/rationing**: when a raw material runs short, which finished products get the limited material first?
- **Overtime/extra shift approval**: is it cheaper to run overtime than risk a stockout and pay for rushed freight later?
- **Co-manufacturer capacity deals**: locking in volume months ahead of promotional calendars.
- **New product introduction (NPI) scheduling**: fitting a new product trial and ramp-up into an already tight schedule.

## Real-world examples

- **Bun bakery changeover**: A bakery making regular buns and a limited-time seasonal bun must schedule the seasonal run in one block to cut down on changeovers. Each changeover needs a full line washdown (to avoid mixing allergens) that can cost over 2 hours of downtime.
- **Protein plant yield variance**: A chicken patty plant's actual yield comes in 3% below standard because the raw chicken varies in size. The plant scheduler must decide whether to run an extra shift to hit the committed volume, or tell Supply Planning about the shortfall so they can decide on substitutions or send priority stock to certain DCs.
- **Co-packer capacity crunch during promotion season**: Before a big national promotion, a co-manufacturer that also makes product for other QSR brands has little spare capacity. The account team has to lock in priority production slots months ahead, and the Solution Analyst may build a report showing committed vs. available capacity by week to support that.
- **HACCP hold affects downstream orders**: A batch of sauce fails a bacteria test and is put on hold. That batch was already promised to certain DC orders, so Supply Planning has to quickly find another source or delay shipments. The analyst may be asked to trace which DCs and future outbound loads used that lot number.

## Enterprise systems involved

- **SAP ECC / S4HANA PP (Production Planning) module** — the core system for MPS, BOM, routing, and production orders.
- **MES (Manufacturing Execution System)** — runs plant-floor work, captures machine data, tracks production in real time.
- **APS (Advanced Planning Systems)** — like SAP IBP, Blue Yonder, or Kinaxis RapidResponse — used for capacity-limited scheduling and "what-if" testing.
- **LIMS (Laboratory Information Management System)** — holds quality/lab test results used for HACCP release decisions.
- **Batch/Lot Traceability systems** — often built into the ERP, but sometimes a separate tool used for recalls.
- **EDI** — used to exchange production forecasts/schedules with co-manufacturers not on the same ERP.
- **Power BI / Tableau** — dashboards for plant performance (OEE, scrap, schedule adherence).

## Data flow

```mermaid
sequenceDiagram
    participant SP as Supply Planning (SAP IBP)
    participant MPS as Master Production Scheduling
    participant MES as Plant MES
    participant QA as Quality/LIMS
    participant ERP as SAP ECC/S4 (PP/MM)
    participant WMS as Warehouse (WMS)

    SP->>MPS: Planned orders (SKU, qty, due date)
    MPS->>ERP: Firm production orders
    ERP->>MES: Release order to plant floor
    MES->>MES: Execute production, capture actuals
    MES->>QA: Submit batch for testing
    QA-->>MES: Pass / Hold / Reject
    MES->>ERP: Confirm actual output, yield, scrap
    ERP->>WMS: Finished goods receipt (post to inventory)
    WMS->>SP: Inventory position update (closes the loop)
```

## Common challenges

- **Forecast changes vs. long-lead capacity commitments**: capacity is often booked 4-13 weeks ahead, but forecasts change weekly. Analysts often get pulled into "why didn't the plant make what the current forecast says" conversations, when the real answer is the plant already committed to an older forecast.
- **Co-manufacturer data lag**: many co-packers don't have live system connections, so production confirmations come by manual file, or even email/spreadsheet, causing a day or more of visibility gaps.
- **Shelf life vs. build-ahead tension**: making product early to smooth out capacity conflicts with keeping expiration risk low, especially for chilled or perishable items.
- **BOM/routing data drift**: a recipe change (like a new supplier for an ingredient) that isn't updated in the BOM causes yield and cost differences that look like "production problems" but are really data problems.
- **Allergen and changeover sequencing limits**: not all products can run back-to-back because of cross-contamination risk. This limits scheduling more than raw capacity math suggests.
- **Multi-tier visibility**: when a co-manufacturer outsources part of its own work, seeing the true capacity limits becomes harder.

## Best practices

- Always check BOM/routing accuracy before trusting any yield or capacity variance analysis. Bad master data is the #1 cause of "why don't the numbers match."
- Build capacity checks into the planning cycle (rough-cut capacity planning) instead of finding out the plant can't do it only after the fact.
- Keep a clear path for QA holds so downstream planning is notified within hours, not days.
- Where co-manufacturers lack system connections, use a simple standard file or EDI exchange (production confirmation, lot/batch detail) to cut manual reconciliation.
- Track changeover matrices clearly (which product-to-product switches are costly) so scheduling — manual or system-driven — respects real sequencing limits.
- Regularly check "produced but not yet receipted" finished goods. A delay in system receipt understates available inventory and can cause false stockout alerts.

## How a Solution Analyst interacts with this topic

- **Master data setup**: setting up and maintaining BOMs, routings, work centers, and capacity calendars in SAP PP or similar tools; checking that a BOM change (like a new packaging vendor) is applied correctly across all affected products.
- **Requirements gathering**: working with plant operations to document how a new production line or new co-manufacturer relationship should be set up in the ERP/MES.
- **Data mapping**: mapping fields between a co-manufacturer's file-based production confirmations and the ERP's expected format (EDI 830/850/856-style mappings or custom flat files).
- **UAT testing**: testing production order creation, confirmation postings, and finished goods receipt during an ERP or MES upgrade/rollout.
- **Troubleshooting discrepancies**: figuring out why system-reported yield doesn't match what the plant reports — often a unit-of-measure conversion error or a BOM version mismatch.
- **Reporting**: building or maintaining Power BI/Tableau dashboards for OEE, scrap rate, and schedule adherence used in plant performance reviews.
- **Functional specs**: writing specs for new features like automated capacity-limited scheduling or alerts when a QA hold affects promised inventory.

## Common interview/workplace questions

- **"Walk me through how a forecast becomes an actual production order."** — Trace it: forecast to supply plan to MPS to firm production order to plant execution to quality release to finished goods receipt.
- **"What's the difference between make-to-stock and make-to-order, and which is more common in QSR?"** — MTS is used for high-volume staples (buns, patties) because of strict service needs. MTO shows up for low-volume or specialty items.
- **"How would you investigate a yield variance between standard and actual?"** — Check BOM accuracy first, then routing/scrap assumptions, then actual material quality, then look for unit-of-measure conversion issues.
- **"What happens when a batch fails a HACCP/quality test after it's already been promised to shipments?"** — Explain the need for an immediate hold, finding another source of inventory, and using lot-level tracing to find all affected orders.
- **"How do you balance production efficiency (fewer changeovers) with service level (having the right product ready on time)?"** — Talk about changeover matrices, block scheduling, and the tradeoff against forecast accuracy and shelf life.
- **"What data would you need to check if a co-manufacturer can support a new promotional volume spike?"** — Past capacity use, committed volume from other customers, changeover time, and how long it takes to scale up labor/shifts.
- **"How do you keep BOM/routing master data accurate over time?"** — A change control process tied to engineering/quality sign-off, regular audits, and checking against actual usage data.
- **"Describe a time you had to reconcile conflicting data between a plant system and the ERP."** — Give a structured answer: find the discrepancy, trace the data flow, find the root cause (timing lag, mapping error, master data), and propose a fix.

## Summary

Manufacturing turns the demand and supply plan into real, quality-approved product. It's shaped by real-world limits — capacity, changeovers, shelf life, and food safety — that planning systems don't always fully capture. Solution Analysts spend most of their time here keeping the master data (BOM, routings) and data flows (production confirmations, quality releases, finished goods receipts) accurate, connecting plant floor reality to the planning and distribution systems downstream. Getting this right is what stops "the plan says one thing, the plant did another" from becoming a constant, trust-damaging problem.

## Related Topics

- [Supply Planning](04-Supply-Planning.md)
- [Procurement](07-Procurement.md)
- [Warehouse Operations](09-Warehouse-Operations.md)
- [Inventory Management](05-Inventory-Management.md)
- [Master Data](16-Master-Data.md)
- [Enterprise Systems](17-Enterprise-Systems.md)
- [Supply Chain KPIs](18-Supply-Chain-KPIs.md)
