# Replenishment

## Overview

If inventory management is the rule book, replenishment is the engine that acts on it — deciding "order this SKU, this amount, right now" and turning that into a purchase order, transfer order, or production order. Replenishment takes the safety stock, reorder points, and order-up-to targets set by inventory management and turns them into action, every day, for every SKU and location in the network.

In a HAVI-style operation supporting McDonald's, replenishment isn't a single event. It happens in layers across the network. A plant produces goods for a regional distribution center (RDC). The RDC then refills local market DCs. The local DC then refills individual restaurants. Each step has its own lead time, order schedule, minimum order size, and truck-space limit. A change anywhere — say, a supplier delay upstream — ripples through every step below it. This is why replenishment logic (min/max, reorder point, DRP, VMI — all explained below) is one of the most hands-on areas a Solution Analyst works in. It's where planning theory meets the daily question of "did the order generate correctly, and did the truck actually get full?"

## Why this matters

Replenishment turns supply chain theory into a real truck, a real dock appointment, and a real pallet in a restaurant's walk-in freezer. Even a perfectly designed safety stock policy is useless if the replenishment logic that uses it is broken. A wrong reorder point, a forgotten lead time update after a supplier change, or a min/max setting that hasn't been reviewed since a menu change — all of these cause real stockouts and real excess stock, no matter how good the forecast or inventory policy was.

Restaurants often have very little storage space (a McDonald's has a walk-in cooler and a few freezers, not a warehouse). So replenishment also has to work within tight physical limits on order size and frequency, not just what's mathematically "best."

## Business problem being solved

Replenishment answers the question inventory management leaves open: given the rules (safety stock, service level), exactly when do we trigger an order, and for how much? It has to balance:

- Demand pulling stock down at each location
- Supply limits (lead time, minimum order size, truck space)
- Multiple levels of the network that all need to stay in sync (a local DC can't order more than the RDC actually has)
- Cost efficiency (full truckloads vs. partial loads, order frequency vs. holding cost)
- Real-world limits (dock scheduling, restaurant storage space, driver hours)

## Business objectives

- Make sure every location has what it needs, when it needs it, without manual work for most SKUs
- Cut transportation cost by filling trucks fully and combining orders where possible
- Keep stock levels in sync across the network so upstream DCs aren't caught off guard by downstream demand
- Reduce planner workload on routine, predictable SKUs so they can focus on problem cases
- Support vendor-managed inventory (VMI — explained below), where suppliers handle replenishment themselves
- Keep order patterns consistent so restaurants can plan staff and prep around predictable delivery days and amounts

## Where this fits in the end-to-end supply chain

```mermaid
flowchart TD
    subgraph Planning Layer
        A[Demand Forecast] --> B[Inventory Policy<br/>Safety Stock, ROP, Order-Up-To]
    end
    subgraph Execution Layer - Replenishment
        B --> C{Replenishment Trigger}
        C -->|Min/Max breach| D[Generate Replenishment Order]
        C -->|DRP time-phased plan| D
        C -->|VMI supplier-triggered| D
    end
    D --> E[Procurement / PO Issuance]
    E --> F[Supplier / Plant]
    F --> G[RDC]
    G --> H[Local Market DC]
    H --> I[Restaurant]
    G -. DRP cascades down .-> H
    H -. DRP cascades down .-> I
```

Replenishment sits between inventory rules and procurement/physical execution. It's the translator that turns "we need to keep X days of supply" into "place this order, for this amount, today."

## Stakeholders involved

- **Replenishment Analysts/Planners** — watch exception queues, adjust settings, manage order releases
- **Inventory Planners** — supply the policy numbers replenishment logic runs on
- **Procurement/Buyers** — turn replenishment needs into real purchase orders with suppliers
- **Transportation Planners** — need order amounts early enough to plan efficient truck loads
- **Warehouse Operations** — receive and process the resulting shipments
- **Restaurant Operations / Field Consultants** — the people receiving stock, whose storage limits and delivery-day preferences shape the rules
- **Suppliers (in VMI arrangements)** — directly responsible for watching inventory and triggering their own shipments
- **IT/Solution Analysts** — set up and maintain the replenishment settings and system logic

## Inputs

- Current on-hand inventory by location
- Safety stock, reorder point, and order-up-to levels (from inventory management)
- Open orders / in-transit inventory
- Supplier lead times and how reliable they are
- Minimum order quantities (MOQs) and case-pack/pallet setups
- Truck capacity and route limits
- Restaurant order calendar (delivery days, order cutoff times)
- DRP time-phased supply/demand plan across the network
- VMI agreements and supplier data feeds

## Outputs

- Replenishment orders / planned orders (to become POs or transfer orders)
- DRP-generated time-phased needs by network level
- Exception reports (stockout risk, extra stock in the pipeline, urgent needs)
- Order combining suggestions for transportation
- Vendor-managed inventory performance reports

## Common terminology

- **Reorder Point (ROP)** — the stock level that triggers a new order; usually ROP = (average demand × lead time) + safety stock
- **Min/Max** — a simple method where an order triggers when stock drops to "min" and is ordered back up to "max"
- **Order-Up-To Level (Order-Up-To / Base Stock Level)** — the target stock level an order should bring you up to; common in systems reviewed on a fixed schedule
- **DRP (Distribution Requirements Planning)** — planning logic that pushes needs backward from the point of use through each level of the distribution network, similar to MRP but for distribution instead of manufacturing
- **VMI (Vendor-Managed Inventory)** — an arrangement where the supplier watches the customer's stock levels and decides when and how much to ship, instead of the customer placing orders
- **Continuous Replenishment (CRP)** — a VMI variant driven by real sales/usage data feeding straight to the supplier
- **Echelon** — one level in the distribution network (e.g., plant, RDC, local DC, restaurant)
- **Pipeline inventory / in-transit inventory** — stock that has shipped but hasn't arrived yet; this must be counted against needs to avoid ordering it twice
- **Lot-for-lot** — ordering exactly what's needed for a period, with no extra batching
- **Truck-fill optimization** — adjusting order sizes to make the most of a truck's space and weight limit
- **Push vs. pull replenishment** — push sends stock based on a plan; pull sends stock based on actual usage

## Important KPIs

- **On-time, in-full (OTIF) delivery %** — did the order arrive complete and on schedule
- **Order fill rate** — percent of the ordered amount actually delivered
- **Forecast-to-order accuracy** — how closely actual order amounts matched the plan
- **Truck-fill utilization %** — how efficiently truck space and weight were used
- **Number of emergency/expedited orders** — a sign of how well the normal replenishment logic is working
- **Planner touch rate** — percent of orders needing manual work versus running automatically
- **VMI service level** — service performance specifically for supplier-managed SKUs
- **Days of Supply post-replenishment** — confirms orders land at the target stock level

## Common business decisions

- Should a SKU run on simple min/max, or does its volume/importance justify full DRP treatment?
- What review schedule (daily, twice a week, weekly) fits a restaurant's storage space and delivery schedule?
- When a supplier proposes a VMI arrangement, does the cost/service tradeoff make sense, or does it create too much dependency risk?
- How do you handle a lead time change (say, a supplier moves production and lead time goes from 2 days to 4)? Do you recalculate the reorder point across the whole network right away, or phase it in?
- When RDC supply is limited (say, a production shortfall), how do you fairly share limited stock across local DCs — by historical demand, by service level priority, or by contract terms?
- Should orders be combined across SKUs/suppliers for better truck-fill, even if that means ordering a bit early or late compared to the exact reorder point signal?
- How much manual override should planners have over system-generated orders, and when should they use it?

## Real-world examples

**Restaurant-level min/max for paper goods.** A restaurant's cup/lid combo runs on simple min/max: min = 3 days of supply, max = 7 days, reviewed twice a week. This is kept simple on purpose, since the SKU is low-risk, low-variability, and the restaurant has limited storage. There's no point running complex DRP math for a $0.02 cup.

**DRP cascade for frozen patties across three levels.** A plant produces beef patties weekly. DRP takes the RDC's expected demand (built from restaurant-level usage rolled up through the local DC), nets it against on-hand and in-transit stock at each level, and sends a time-phased need back to the plant. This way, the plant knows two weeks out that RDC #4 will need an extra truckload because of a regional promotion, instead of finding out only when the RDC's reorder point trips with just 3 days of lead time to react.

**VMI with a paper/packaging supplier.** A large packaging supplier has a VMI agreement: they see DC inventory levels and usage data directly, and they decide when to ship truckloads to hit an agreed service level and stock range. This moves replenishment planning work from HAVI's team to the supplier, but needs solid data-sharing (usually EDI 852 — Product Activity Data) and clear contract rules so the supplier doesn't ship too much or too little.

**Allocation during a supply shortfall.** A weather event cuts a produce supplier's lettuce harvest by 30% for two weeks. Replenishment logic, with human oversight, has to split the limited supply across local DCs — usually based on contract commitments and restaurant volume tiers, rather than just running standard reorder logic, which would send too much to whichever DC's reorder point happened to trip first.

**Order-up-to logic ahead of a promotion.** Two weeks before a new sandwich launch, the local DC's order-up-to level for the new bun SKU is raised well above its normal level to build up stock early. This is because standard reorder-point logic, built on past average demand, would under-order for the launch spike.

```mermaid
sequenceDiagram
    participant Store as Restaurant
    participant LDC as Local DC
    participant RDC as Regional DC
    participant Plant as Supplier Plant

    Store->>LDC: Consumption/order (twice weekly)
    LDC->>LDC: Check inventory vs ROP
    LDC->>RDC: Replenishment order (if ROP breached)
    RDC->>RDC: DRP nets demand vs on-hand + in-transit
    RDC->>Plant: Time-phased requirement / PO
    Plant->>RDC: Production + shipment (lead time)
    RDC->>LDC: Shipment
    LDC->>Store: Delivery
    Note over Store,Plant: Each echelon's order becomes<br/>demand input for the echelon above it
```

## Enterprise systems involved

- **SAP ECC/S4HANA (MM, SD, APO/IBP)** — reorder point and MRP-style replenishment logic, PO/transfer order creation
- **Blue Yonder (JDA) Fulfillment / Demand & Fulfill** — advanced DRP and multi-level replenishment planning
- **o9 Solutions** — a planning platform for DRP and network-wide replenishment simulation
- **Kinaxis RapidResponse** — fast what-if testing for allocation and shortage scenarios
- **Manhattan Associates WMS** — handles receiving/putaway of shipments, reports actual on-hand back to planning
- **EDI 852/856/846** — standard formats for Product Activity Data (VMI), Advance Ship Notice, and Inventory Advice between trading partners
- **Power BI / Tableau** — dashboards for exceptions, OTIF, and fill rate reporting

## Data flow

```mermaid
flowchart LR
    A[On-hand Inventory] --> D[Replenishment Engine]
    B[Safety Stock / ROP / Order-Up-To] --> D
    C[Open Orders / In-Transit] --> D
    E[Lead Time & MOQ Master Data] --> D
    D --> F[Planned Replenishment Order]
    F --> G[Procurement: PO Creation]
    F --> H[Transportation: Load Building]
    G --> I[Supplier]
    I --> J[Receiving / WMS]
    J --> A
```

## Common challenges

- **Bullwhip effect across the network** — small demand swings at the restaurant level get bigger as they move up through local DC, RDC, and plant, unless good forecasting and DRP smoothing calm them down
- **Stale master data** — lead time, MOQ, or case-pack data that wasn't updated after a supplier change, causing reorder points to be wrong every time
- **In-transit visibility gaps** — if the system doesn't correctly track what's already shipped but not yet received, it counts stock twice and over-orders
- **Truck-fill vs. service level tension** — waiting to combine an order for a fuller truck can push delivery past when the location actually needs it
- **VMI trust and data-sharing friction** — suppliers need accurate, timely inventory data, and any gap in that data weakens the whole arrangement
- **Allocation fairness during shortages** — deciding who gets limited supply first is as much a business/contract decision as a math one
- **Restaurant storage limits overriding "ideal" math** — the mathematically best order-up-to level means nothing if it doesn't physically fit in a walk-in freezer
- **Promotional ramp timing** — replenishment logic built on past averages naturally lags behind a demand spike unless someone manually adjusts it ahead of time

## Best practices

- Group SKUs by importance/volume and assign the right method — simple min/max for low-risk items, full DRP for high-volume/high-importance items
- Keep lead time and MOQ data actively managed, with a clear owner and a trigger for updates (e.g., any supplier change automatically flags a lead time review)
- Build manual override/exception workflows for known demand shocks (promotions, weather, shortages) instead of relying only on system-triggered logic
- Regularly check that in-transit/on-order visibility matches between the warehouse, transportation, and planning systems, to avoid double- or under-ordering
- For VMI relationships, set clear service level agreements, stock range limits, and a regular review of supplier performance
- Use DRP simulation tools (Kinaxis, o9) to test allocation logic before a known supply-constrained event
- Match replenishment order frequency to restaurant operations (delivery days, staff schedules, storage space) rather than pure mathematical optimization
- Watch "planner touch rate" as a health metric — a rising rate of manual work usually signals a setting or data problem, not more complexity

## How a Solution Analyst interacts with this topic

- **Configuring replenishment parameters** — setting up reorder points, min/max values, and order-up-to levels in SAP/Blue Yonder based on the rules handed down from inventory management
- **Master data maintenance** — making sure lead times, MOQs, and case-pack data are accurate and get updated when supplier terms change
- **Exception troubleshooting** — figuring out why a replenishment order didn't generate (or generated wrong), often by tracing through on-hand, in-transit, and reorder point data to find the gap
- **Building DRP logic/functional specs** — writing requirements for how time-phased planning should flow across the network, including rules for counting in-transit stock
- **VMI onboarding** — mapping data feeds (EDI 852/856) between the company and a VMI supplier, testing that usage data flows correctly and triggers the right supplier action
- **UAT for replenishment system changes** — testing that a new reorder point calculation or DRP engine produces sensible, checkable order recommendations before go-live
- **Reporting and dashboards** — building OTIF, fill rate, and exception dashboards that replenishment planners use every day
- **Cross-functional coordination** — working with transportation planning to line up order timing/amounts with efficient truck-fill, and with procurement so replenishment needs turn into POs smoothly

## Common interview/workplace questions

1. **"Explain the difference between reorder point and order-up-to (periodic review) replenishment."** — ROP is checked continuously, triggering an order whenever stock crosses a threshold. Order-up-to is usually checked on a fixed schedule, ordering up to a target level regardless of the exact trigger point.
2. **"What is DRP and how does it differ from MRP?"** — DRP applies MRP-style time-phased planning to a distribution network (multiple levels of stock) instead of manufacturing parts/materials. It pushes demand signals from the point of use back through DCs to the source.
3. **"How would you troubleshoot a replenishment order that generated for the wrong quantity?"** — Check on-hand accuracy, in-transit/open order counting, safety stock and lead time settings, and case-pack/unit conversion logic. Most errors trace back to one of these four things.
4. **"What is VMI and what are the risks of adopting it with a supplier?"** — The supplier controls replenishment timing/amount based on shared inventory data. The risk is poor data quality, too much reliance on the supplier's judgment, and less direct control over stock levels — managed with clear agreements and guardrail ranges.
5. **"How does the bullwhip effect show up in a multi-level replenishment network, and how do you dampen it?"** — Small demand swings get bigger as they move upstream. Reduce this with better demand visibility (sharing sales data), smoothing logic, and cutting unnecessary batching or order delays.
6. **"If a restaurant has limited freezer space, how does that affect replenishment design?"** — Order frequency needs to go up and order-up-to levels need to be capped by physical space, even if that's less "efficient" than a larger, less-frequent order from a pure cost view.
7. **"How do you decide which SKUs go on VMI versus standard replenishment?"** — Consider the supplier's capability and trustworthiness, how critical the SKU is, whether the data integration is realistic, and whether giving up control makes sense — usually tried first on high-volume, steady-demand categories.
8. **"Walk me through how a supply shortage should be allocated across multiple DCs."** — Explain fair-share/priority allocation based on contract commitments and past demand, and why human oversight matters during a shortage instead of letting automatic reorder logic run unchecked.

## Summary

Replenishment is the daily engine of the supply chain — it turns inventory policy into real orders, every day, across every level from supplier to restaurant. It has to balance math (reorder points, DRP time-phasing) against real-world limits like restaurant storage, truck economics, and supplier reliability. A Solution Analyst's value here is keeping the master data (lead times, MOQs, safety stock settings) clean, fixing the exceptions that come up, and making sure systems match how the business actually needs to run — not just what the textbook formula says.

## Related Topics

- [Inventory Management](05-Inventory-Management.md)
- [Supply Planning](04-Supply-Planning.md)
- [Procurement](07-Procurement.md)
- [Distribution Network](11-Distribution-Network.md)
- [Transportation](10-Transportation.md)
- [Warehouse Operations](09-Warehouse-Operations.md)
- [Supply Chain KPIs](18-Supply-Chain-KPIs.md)
