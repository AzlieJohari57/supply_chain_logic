# Warehouse Operations

## Overview

Warehouse Operations is the physical and system-driven engine of the distribution center (DC): receiving product from plants and suppliers, storing it the right way, picking and packing orders, and loading trucks for delivery. In a HAVI-style QSR distribution model, one DC might handle frozen beef and chicken, chilled dairy and produce, and ambient (room-temperature) paper goods and toys — often out of the same building, moved through different temperature zones, and combined onto a single truck for one restaurant delivery.

This is the part of the supply chain where "the plan" becomes physical reality. A perfect demand forecast and a perfectly run production batch mean nothing if the DC can't receive, store, pick, and ship the product accurately and on time. For Solution Analysts, Warehouse Operations is one of the most system-heavy areas. Almost every physical move is tracked, checked, and reported through a WMS (Warehouse Management System — the software that runs the DC), and a large share of an analyst's time goes toward setting up, testing, and fixing that system.

## Why this matters

Mistakes at the DC are very visible and expensive to fix later. A wrong pick that sends frozen fries to a restaurant instead of the raw chicken they ordered shows up as a shortage the next morning, often escalated by restaurant staff within hours. A bad storage decision that puts a fast-moving product in a hard-to-reach spot quietly drains labor efficiency every day. DCs run on tight labor budgets and thin margins, so even small gains in pick accuracy, receiving speed, or labor efficiency add up to large savings once you multiply them across dozens of DCs and thousands of daily orders.

## Business problem being solved

Warehouse Operations answers: **how do we receive, store, and prepare inventory so the right product, in the right condition and amount, gets loaded onto the right truck at the right time — as efficiently and accurately as possible?**

The hard part is balancing competing limits: temperature-controlled storage space is limited and costly, labor is scarce and costly with shift rules, outbound trucks have fixed departure times tied to restaurant delivery slots, and product has a shelf-life clock running the whole time it sits in the building.

## Business objectives

- **Order accuracy** — the right product, right amount, right condition, every time.
- **Labor productivity** — pick and receive as many units per labor hour as possible without hurting accuracy or safety.
- **Inventory integrity** — system inventory must match physical inventory (a key input to [Inventory Management](05-Inventory-Management.md)).
- **On-time truck loading** — outbound loads must be ready to meet Transportation's departure schedule.
- **Product quality/safety** — especially keeping chilled/frozen product at the right temperature the whole time (tied to [Cold Chain Logistics](12-Cold-Chain-Logistics.md)).
- **Space utilization** — making good use of costly temperature-controlled space.
- **Cost per unit handled** — a core DC cost metric tracked closely by operations leaders.

## Where this fits in the end-to-end supply chain

The DC sits between Manufacturing/Procurement (inbound) and Transportation/restaurants (outbound). It's also often a cross-dock point in QSR networks, where product barely touches storage before being resorted onto outbound trucks.

```mermaid
flowchart LR
    A[Manufacturing / Suppliers] --> B[Inbound Receiving]
    B --> C{Storage Strategy}
    C -->|Store| D[Putaway to Slot]
    C -->|Cross-Dock| E[Direct to Outbound Staging]
    D --> F[Picking<br/>Each / Case / Pallet]
    F --> G[Packing / Consolidation]
    E --> G
    G --> H[Outbound Staging & Loading]
    H --> I[Transportation]
    I --> J[Restaurant / Store]
```

## Stakeholders involved

- **DC/Warehouse Managers** — own daily execution and labor scheduling.
- **Inventory Control / Cycle Count teams** — keep inventory accuracy in check.
- **Warehouse Supervisors and Leads** — manage shift-level receiving, putaway, picking, and loading.
- **WMS Administrators** — set up storage logic, wave planning rules, and system workflows.
- **Labor Management analysts** — set and track labor standards.
- **Transportation/Dispatch** — coordinates outbound trailer availability and departure times with the DC.
- **Quality/Food Safety** — checks temperature logs, cleanliness, and FEFO rule compliance.
- **Solution Analysts** — set up and fix the WMS, build reports, and connect DC operations with planning and IT.

## Inputs

- Inbound purchase orders / production order receipts (from Manufacturing and Procurement)
- Advance Ship Notices (ASNs) from suppliers/plants — early notice of what's arriving
- Customer/restaurant orders (from Replenishment)
- Item master data (size, weight, temperature zone, pallet setup)
- Storage rules and warehouse layout/location data
- Labor standards and shift schedules
- Outbound transportation schedule (truck appointments, cutoff times)

## Outputs

- Receiving confirmations and putaway confirmations
- Real-time inventory position updates
- Pick lists / pick confirmations
- Packed and staged outbound orders
- Bill of lading and load manifests handed to Transportation
- Cycle count and inventory accuracy reports
- Labor productivity reports
- Exception reports (damages, shortages, temperature problems)

## Common terminology

| Term | Meaning |
|---|---|
| **Receiving** | Physically and systematically accepting inbound product against a purchase order or ASN. |
| **Putaway** | Moving received product from the dock to its assigned storage spot. |
| **Slotting** | Assigning products to specific warehouse locations based on how fast they move, their size, and how they need to be handled. |
| **Cross-Docking** | Moving inbound product straight to outbound staging with little or no storage, cutting down time out of temperature control. |
| **Each-Pick / Case-Pick / Pallet-Pick** | The three common picking sizes — single units, full cases, or full pallets — each needing different labor and equipment. |
| **Wave Planning** | Grouping and releasing a batch of outbound orders together to pick more efficiently. |
| **Cycle Counting** | Regular, scheduled partial inventory counts (instead of one full count) used to keep accuracy without stopping operations. |
| **FEFO (First-Expired-First-Out)** | Picking logic that sends out the product closest to its expiration date first — critical for perishable food. |
| **FIFO (First-In-First-Out)** | Picking logic based on the order items were received, not their expiration date. |
| **Temperature Zones** | Separate storage/handling areas in a DC — usually ambient (dry), chilled, and frozen. |
| **Dock-to-Stock Time** | Time from truck arrival to when the product shows up as available in system inventory. |
| **Yard Management** | Managing trailer movement and staging in the yard outside the building (see also [Transportation](10-Transportation.md)). |
| **Labor Management System (LMS)** | Tracks labor standards and actual performance per task. |
| **Directed Putaway/Picking** | The WMS assigns the exact task and location automatically, rather than leaving it to the worker's judgment. |

## Important KPIs

- **Order/Pick Accuracy %** — picks that exactly match the order, with no shorts, extras, or wrong items.
- **On-Time Load Completion %** — outbound loads ready by the scheduled truck departure.
- **Dock-to-Stock Time** — how fast inbound product becomes usable, visible inventory.
- **Units per Labor Hour (UPH)** — core labor productivity metric, often tracked by task (receiving, picking, loading).
- **Inventory Accuracy %** — how often the system count matches the physical count from cycle counts.
- **Cube/Space Utilization %** — how efficiently storage space is used, especially in tight chilled/frozen zones.
- **Damage/Shrink Rate** — product lost to handling damage, temperature problems, or theft.
- **Cost per Case/Unit Handled** — a blended cost metric used to compare DCs across the network.
- **Temperature Compliance %** — how much time product stays within the required temperature range.

## Common business decisions

- **Cross-dock vs. store**: for perishable, fast-moving items, should the DC cross-dock straight to outbound to cut time out of temperature control, or is short-term storage fine?
- **Slotting strategy**: should a fast-moving frozen product get a prime spot near the pack area, even if a slower-moving product then gets a less handy spot?
- **Pick method selection**: each-pick (labor-heavy, needed for small restaurant orders) vs. case-pick vs. full-pallet-pick, and whether to invest in pick-to-light, voice-pick, or barcode scan technology.
- **Labor deployment**: how many workers go on receiving vs. picking vs. loading during a shift, especially around busy inbound/outbound times.
- **Cycle count frequency and method**: counting based on how fast items move (count fast-movers more often) vs. how often to do a full physical inventory.
- **Wave release timing**: batching orders to cut travel time vs. releasing continuously to meet tight truck cutoffs.
- **Temperature zone capacity**: how much of the building's limited frozen/chilled space to give to promotional volume surges (like ahead of a national promotion).

## Real-world examples

- **Cross-dock sequencing for cold chain**: A DC receiving frozen and chilled product from a dozen suppliers each morning has to decide which trailer gets a dock door first. A chilled dairy trailer sitting in line too long risks going above safe temperature, while a frozen trailer has a bit more buffer time. The dock scheduling logic (often run by the WMS or yard management system) directly reflects this risk order.
- **Each-pick for restaurant orders**: Unlike retail DCs that often ship full pallets, a QSR DC often each-picks or case-picks, because one restaurant's daily order might only need 3 cases of an item, not a full pallet. This means more labor per order, which is why pick productivity is tracked so closely.
- **Slotting a new promotional item**: When a new limited-time menu item launches, the DC has to fit a new product into an already-full frozen zone, sometimes moving slower items to overflow storage, and reset pick paths for the promotion — then undo it all once the promotion ends.
- **Cycle count discrepancy investigation**: A cycle count finds a 200-case gap on a fast-moving item. The investigation usually checks: was there an unposted receipt, a bad pick that wasn't caught, a location mix-up (same product in two spots), or a scanning error. This is a classic troubleshooting task for a Solution Analyst working with inventory control.
- **Peak season labor surge**: Around a big national promotion, the DC hires temporary workers and needs the WMS to offer simple, guided steps (like pick-to-light or clear scan prompts) so new workers can be productive fast without much training.

## Enterprise systems involved

- **Manhattan Associates WMS** — one of the most widely used top-tier WMS platforms in food distribution, handling receiving, putaway, wave planning, and picking.
- **Blue Yonder WMS** — another major WMS platform, often paired with Blue Yonder's broader planning tools.
- **SAP EWM (Extended Warehouse Management)** — used where the company standardizes on SAP, closely built into S4HANA.
- **Labor Management Systems (LMS)** — sometimes part of the WMS, sometimes a standalone tool, tracking labor standards.
- **RFID / Barcode Scanning Systems** — for real-time tracking of receiving, putaway, and pick confirmations.
- **Yard Management Systems (YMS)** — manage trailer check-in, dock door assignment, and trailer moves in the yard.
- **Voice-Pick / Pick-to-Light Systems** — hands-free or visual picking tools connected to the WMS.
- **Power BI / Tableau** — DC performance dashboards (productivity, accuracy, on-time loading).
- **EDI** — ASN (856), PO (850), and inventory update messages connecting suppliers, plants, and the WMS.

## Data flow

```mermaid
sequenceDiagram
    participant SUP as Supplier/Plant
    participant WMS as WMS (Manhattan/Blue Yonder/SAP EWM)
    participant RF as RF Scanner/Handheld
    participant LMS as Labor Mgmt System
    participant TMS as Transportation/Dispatch
    participant ERP as ERP (Inventory Ledger)

    SUP->>WMS: ASN (EDI 856) - advance ship notice
    SUP->>WMS: Physical truck arrival
    RF->>WMS: Receiving confirmation (scan)
    WMS->>ERP: Post inventory receipt
    WMS->>WMS: Generate putaway task
    RF->>WMS: Putaway confirmation
    WMS->>WMS: Wave planning / order release
    RF->>WMS: Pick confirmation
    WMS->>LMS: Task time capture (productivity)
    WMS->>TMS: Load ready / manifest generated
    TMS->>WMS: Truck departure confirmation
    WMS->>ERP: Inventory decrement (shipped)
```

## Common challenges

- **System vs. physical inventory drift**: scanning errors, unposted adjustments, or workarounds during system downtime cause the WMS and physical reality to disagree, which throws off every downstream planning number.
- **Temperature zone congestion**: limited chilled/frozen space means promotional volume spikes force tough choices between overflow storage (with more handling risk) or turning away inbound trailers.
- **Labor variability**: seasonal, holiday, and promotional peaks need temp labor that's less efficient and more error-prone, hurting productivity and accuracy at the same time.
- **Master data quality**: wrong item sizes/weights or missing temperature zone flags in the item master cause slotting and putaway errors that lead to slower picking.
- **Wave planning vs. tight truck cutoffs**: batching orders for pick efficiency can conflict with needing to release urgent orders individually to catch a truck that's about to leave.
- **Cross-system latency**: a delay between the physical scan and the system update (especially with spotty RF connection in freezer zones, where handheld devices are notoriously unreliable) creates short-term visibility gaps.
- **New DC / system go-live risk**: switching from one WMS to another (or from paper processes to a WMS) is one of the riskiest projects in the network, because operations can't simply pause during the switch.

## Best practices

- Use directed putaway and directed picking wherever possible. Worker guesswork is the single biggest cause of slotting and pick errors.
- Set FEFO logic as the default in the WMS for all perishable products. A system that defaults to FIFO for food is a quality risk waiting to happen.
- Build cycle counting into daily operations by how fast items move, instead of relying only on full physical inventories now and then.
- Keep item master data (size, temperature zone, pallet setup) carefully maintained. Most slotting and space problems trace back to bad data, not bad logic.
- Design dock scheduling rules that account for product temperature sensitivity, not just when the carrier arrives.
- Check RF/scanning connection in freezer and dock areas during any system rollout. Hardware reliability in extreme cold is often underestimated.
- Reconcile "received but not put away" and "picked but not shipped" queues at shift change to stop inventory visibility gaps from building up.

## How a Solution Analyst interacts with this topic

- **WMS configuration**: setting up storage rules, wave planning settings, and location data; setting FEFO/FIFO logic by product type.
- **Requirements gathering**: working with DC operations leads to turn a physical process change (like adding a new cross-dock lane) into a system setup requirement.
- **Data mapping**: mapping EDI ASN (856) fields or item master details between a supplier's system and the WMS.
- **UAT testing**: testing receiving, putaway, picking, and loading steps end-to-end before a WMS upgrade or new DC launch; checking edge cases like partial receipts or damaged goods.
- **Troubleshooting discrepancies**: investigating inventory gaps between the WMS and ERP, or figuring out why a pick wave didn't release on schedule.
- **Reporting**: building Power BI/Tableau dashboards for pick accuracy, labor productivity, and on-time load performance used in weekly DC reviews.
- **Functional specs**: documenting requirements for new features, like adding voice-pick support or building automated dock-door scheduling.
- **Go-live/cutover support**: supporting the early days of a WMS migration, watching for data problems and fixing issues in the first days/weeks after go-live.

## Common interview/workplace questions

- **"Explain the difference between cross-docking and traditional putaway/storage — when would you use each?"** — Cross-dock cuts handling and time out of temperature control for fast-moving/perishable items. Storage is needed when inbound and outbound timing don't line up, or to build safety stock.
- **"How would you investigate an inventory accuracy discrepancy found during a cycle count?"** — Check for unposted transactions, duplicate/mixed locations, recent receiving or shipping activity, and scanning/system errors before assuming actual product is missing.
- **"What's FEFO and why does it matter more in food distribution than FIFO?"** — FEFO picks by expiration date instead of receiving order, which is essential for perishables to cut waste and food safety risk.
- **"How do you balance labor efficiency with order accuracy in a picking operation?"** — Talk about directed picking, tech aids (RF/voice/pick-to-light), and the tradeoff of batching orders for efficiency vs. accuracy risk.
- **"Walk me through what happens, system-wise, from a truck arriving at the dock to product being available to pick."** — ASN received, truck check-in, dock assignment, receiving scan, system inventory post, putaway task, putaway confirmation, product now pick-available.
- **"How would you approach slotting for a newly launched promotional item with an unknown demand pattern?"** — Start with an easy-to-reach but not necessarily prime spot, watch early sales speed, and re-slot quickly once real demand data comes in.
- **"What are the risks in a WMS migration/go-live, and how do you mitigate them?"** — Data migration accuracy (item master, open orders, inventory balances), parallel testing, phased cutover, and close support right after go-live.
- **"How does a DC's outbound schedule connect to Transportation's on-time performance?"** — Late or incomplete loading directly causes late truck departures, which cascade into missed delivery times at restaurants.

## Summary

Warehouse Operations is where plans meet physical inventory, run largely through the WMS and measured closely on accuracy, speed, and cost per unit handled. For a Solution Analyst, this domain needs comfort with both the physical process (docks, temperature zones, picking methods) and the systems that run it (WMS, RF scanning, labor management). The two can't be separated — a system setup that ignores physical limits (like how long product can sit in a warm zone) will fail in the building, no matter how clean it looks on paper.

## Related Topics

- [Inventory Management](05-Inventory-Management.md)
- [Cold Chain Logistics](12-Cold-Chain-Logistics.md)
- [Transportation](10-Transportation.md)
- [Distribution Network](11-Distribution-Network.md)
- [Manufacturing](08-Manufacturing.md)
- [Master Data](16-Master-Data.md)
- [Enterprise Systems](17-Enterprise-Systems.md)
