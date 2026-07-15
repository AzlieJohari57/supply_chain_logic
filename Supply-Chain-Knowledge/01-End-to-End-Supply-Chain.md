# End-to-End Supply Chain

## Overview

When you join a supply chain systems team, the first thing you need is the whole picture. Not just the one part you'll work on in month three. You need to see the whole thing, start to finish. That way, when someone says "the DC (distribution center, a warehouse that sends product to stores) had a short-pick on frozen proteins and now three restaurants are out of Quarter Pounders," you know how to place that event on a map. Which system created the order? Which step failed? Who else gets hurt by it?

The classic way to organize this picture is the **Plan / Source / Make / Deliver / Return** framework. It comes from the SCOR model (Supply Chain Operations Reference). This isn't just a fancy term — it's how ERP (Enterprise Resource Planning, the main business software) and planning systems are actually organized. It's how org charts are drawn. It's how teams decide "is this a planning problem or an execution problem?" when something breaks.

- **Plan** — demand planning, forecasting, supply planning, S&OP/IBP. Deciding what should happen.
- **Source** — buying, supplier management, getting raw materials and packaging.
- **Make** — manufacturing, co-packing, portioning, kitting. For a company like HAVI, this might be a facility that cuts and portions beef patties or bakery items before they reach a DC.
- **Deliver** — warehousing, inventory management, transportation, last-mile delivery to the restaurant or store.
- **Return** — reverse logistics: recalls, damaged goods, packaging returns, equipment returns.

Every other document in this knowledge base is a deep look at one part of this loop. This document is the map that shows how the parts connect.

## Why this matters

New analysts often get placed on one team — say, "you're on the replenishment team" — and start thinking that's the whole job. Then a meeting happens where the transportation team says "we can't hit the delivery window because supply planning didn't allocate enough trailers for the promo week." If you don't understand how these pieces connect, you won't know what that means. Understanding the whole flow lets you:

- Trace a problem (a restaurant runs out of stock) back to its real cause (a bad forecast, a slow purchase order, a DC that's full) — even if that cause sits three systems away.
- Scope a project the right way. A "small" change to how demand numbers are calculated can affect buying lead times, DC staffing, and delivery routes.
- Talk clearly with people across the business, not just the ones on your own project.

## Business problem being solved

At its core, the end-to-end supply chain solves one problem: **get the right product, in the right amount, to the right place, at the right time, at the right cost — without the customer ever seeing how hard that is.** The customer might be a restaurant worker expecting a truck at 6 AM, or a shopper expecting a full shelf.

For a company like HAVI, which manages distribution for a fast-food chain, this means a franchise owner in a strip mall in Ohio should never have to think about cattle prices, a fry plant's schedule in Idaho, or fuel costs. The supply chain team and its systems absorb all of that complexity.

## Business objectives

- **Service level** — deliver what was ordered, complete and on time (Case Fill Rate, On-Time-In-Full or OTIF).
- **Cost-to-serve** — keep the total cost (buying + making + storing + shipping) per case as low as possible.
- **Working capital efficiency** — hold only as much inventory as needed to protect service, no more.
- **Resilience** — handle shocks (a supplier's factory fire, a storm closing a highway, a demand spike from a viral menu item) without losing service.
- **Sustainability and compliance** — keep food safe (cold chain), cut waste, and follow tracking rules.

## Where this fits in the end-to-end supply chain

This document *is* the end-to-end view. Here's how the other topics in this knowledge base map onto Plan/Source/Make/Deliver/Return:

```mermaid
flowchart LR
    subgraph PLAN["PLAN"]
        DP["Demand Planning"]
        FC["Forecasting"]
        SP["Supply Planning"]
        SOP["S&OP"]
        IBP["Integrated Business Planning"]
    end

    subgraph SOURCE["SOURCE"]
        PROC["Procurement"]
        SUP["Suppliers / Raw Materials"]
    end

    subgraph MAKE["MAKE"]
        MFG["Manufacturing / Co-Pack / Portioning"]
    end

    subgraph DELIVER["DELIVER"]
        INV["Inventory Management"]
        REPL["Replenishment"]
        WH["Warehouse Operations"]
        DIST["Distribution Network"]
        TRANS["Transportation"]
        CC["Cold Chain Logistics"]
    end

    subgraph CUSTOMER["CUSTOMER"]
        REST["Restaurant / Store"]
    end

    SUP --> PROC --> MFG --> WH
    DP --> FC --> SP --> SOP --> IBP
    IBP -.drives.-> SP
    SP -.drives.-> PROC
    SP -.drives.-> MFG
    MFG --> WH --> DIST --> TRANS --> REST
    REPL -.triggers replenishment orders.-> DIST
    INV -.governs stock levels across.-> WH
    CC -.temperature control spans.-> MFG
    CC -.temperature control spans.-> WH
    CC -.temperature control spans.-> TRANS
    REST -.returns / recalls.-> RET["Return / Reverse Logistics"]
```

In plain words: a menu team decides to launch a new chicken sandwich. **Demand Planning** builds an agreed forecast for it, using Marketing's guess at promo boost. **Forecasting** gives the math behind that number. **Supply Planning** turns the forecast into a production and allocation plan across factories. **Procurement** locks in chicken and bun supply deals. **Manufacturing** (or a partner factory) makes and packs the product. It moves through a **Distribution Network** of regional DCs, following **Inventory Management** rules (safety stock, min/max) and pulled forward by **Replenishment**. **Transportation** — often temperature-controlled, per **Cold Chain Logistics** rules — moves it to the restaurant. **S&OP/IBP** is the monthly check-in that lines all of this up with money targets. If the sandwich sells poorly and stock gets stuck somewhere, **Return/Reverse Logistics** steps in (markdowns, moving stock elsewhere, or write-offs).

## Stakeholders involved

- **Category/Menu teams (the restaurant brand)** — decide what gets sold.
- **Demand Planning & Forecasting analysts** — predict how much will sell.
- **Supply Planning / Network Planning managers** — decide how to deliver it.
- **Procurement / Sourcing** — manage supplier deals.
- **Plant/Manufacturing operations** — make and pack.
- **DC/Warehouse operations managers** — receive, store, pick, ship.
- **Transportation/Logistics managers and carriers** — move product between locations.
- **Franchisee / restaurant operators** — the end customer, they order and receive deliveries.
- **Finance** — owns cost and cash targets.
- **IT/Solution Analysts (you)** — build and maintain the systems that make all of this work, and turn business needs into system rules.

## Inputs

- POS (point-of-sale) data from restaurants/stores — this is checkout/register data.
- Promo and menu calendars.
- Supplier capacity and lead time data.
- Past shipment and sales data.
- Bigger factors (holidays, weather, local events).
- Master data (item, location, customer/vendor lists).

## Outputs

- Purchase orders to suppliers.
- Production schedules to plants.
- Replenishment orders to DCs.
- Delivery schedules/routes to restaurants.
- Reports on cost, fill rate, and inventory.

## Common terminology

- **SCOR model** — the Plan/Source/Make/Deliver/Return framework.
- **Node** — any physical point in the network (plant, DC, restaurant).
- **Lead time** — time between placing an order and getting the goods.
- **Cost-to-serve** — the full cost of getting product to a customer.
- **Bullwhip effect** — small demand changes get bigger as they move upstream through the chain.
- **Network design** — the layout of plants/DCs/routes serving customers.
- **Landed cost** — total cost of a product once it arrives (product + freight + duties + handling).
- **Push vs. pull** — whether product ships based on a forecast (push) or on actual demand (pull).

## Important KPIs

| KPI | What it measures |
|---|---|
| OTIF (On-Time-In-Full) | % of orders delivered complete and on schedule |
| Case Fill Rate | % of ordered cases actually shipped |
| Perfect Order Rate | % of orders with no errors in quantity, time, paperwork, or damage |
| Inventory Turns | How many times inventory cycles per year |
| Cost-to-Serve | Total supply chain cost per unit/case delivered |
| Forecast Accuracy (MAPE/WMAPE) | How close the forecast was to actual demand |
| Cash-to-Cash Cycle Time | Days between paying suppliers and getting paid by customers |

## Common business decisions

- Where to put a new DC to serve a growing group of restaurants.
- Whether to use one supplier or two for a key ingredient (like beef), for safety.
- How much safety stock to keep for a limited-time item versus core menu items.
- Whether a new product launch needs its own production line or can share one.
- How to split limited supply across regions during a shortage.

## Real-world examples

- **New product launch**: A fast-food chain launches a new plant-based burger. Demand Planning guesses too low on early demand, missing by 40%. Supply Planning only set aside a moderate amount of factory space. Result: stockouts in the first two weeks, and the team has to fly in extra frozen product by air (normally shipped by truck) — a scramble across the whole chain shown in the diagram above.
- **Weather disruption**: An ice storm closes a major highway for 48 hours. Trucks can't move product from the regional DC. The safety stock rule (2.5 days of cover) decides whether restaurants on that route stay stocked or run out.
- **Supplier disruption**: A chicken supplier has a recall. Procurement switches to a backup supplier. Supply Planning has to redo the network plan around less supply. Demand Planning tells restaurants to push a different sandwich instead, to protect sales.

## Enterprise systems involved

- **SAP ECC / S4HANA** — the core ERP system: order handling, inventory records, finance.
- **Blue Yonder (JDA) Demand/Fulfillment** — demand planning and replenishment tools used widely in retail/fast-food distribution.
- **o9 Solutions / Kinaxis RapidResponse** — planning platforms that connect demand, supply, and S&OP.
- **SAP IBP** — a planning suite for demand, supply, and inventory.
- **Manhattan Associates WMS** — warehouse management system, runs day-to-day warehouse work.
- **TMS (transportation management systems)** — like Oracle TMS or SAP TM — plans routes and carriers.
- **EDI (Electronic Data Interchange)** — the way POS data, shipping notices, and purchase orders move between business partners.
- **Power BI / Tableau** — dashboards and reports built on top of all the systems above.

## Data flow

```mermaid
sequenceDiagram
    participant Restaurant as Restaurant POS
    participant DP as Demand Planning (IBP/o9)
    participant SP as Supply Planning
    participant ERP as ERP (SAP)
    participant WMS as DC / WMS
    participant TMS as Transportation/TMS

    Restaurant->>DP: Daily sales/consumption data
    DP->>DP: Generate consensus forecast
    DP->>SP: Pass forecast by item/location/week
    SP->>ERP: Create planned orders / POs
    ERP->>WMS: Replenishment orders to DC
    WMS->>TMS: Outbound shipment request
    TMS->>Restaurant: Delivery per route schedule
    Restaurant-->>DP: Actuals feed back for next forecast cycle
```

## Common challenges

- **Data latency** — POS data arriving a day late throws off this week's replenishment.
- **Siloed ownership** — demand, supply, and transportation teams often use different systems that don't talk to each other well, so people fix things by hand.
- **Master data misalignment** — the same item has a different code in the ERP, the WMS, and the planning tool, causing confusing mismatches.
- **Bullwhip amplification** — small order changes at the restaurant level turn into big swings at the plant level.
- **Change management** — marketing changes a menu or promo without giving supply chain systems enough notice.

## Best practices

- Always map a process start to finish before fixing a system — a "forecasting bug" is often really a master data or lead-time setup issue further down the line.
- Build a mental (or real, in Visio/Lucidchart) map of your client's actual DC-to-restaurant network early in any project.
- When troubleshooting, ask "where did this number come from" before assuming the reporting system is wrong.
- Keep a glossary of client-specific terms — every account has its own shorthand for stores, DCs, and item groups.

## How a Solution Analyst interacts with this topic

You rarely "own" the end-to-end process, but you constantly need to reference it:
- When gathering requirements for a system change, map which systems and teams upstream and downstream are affected — not just the one system you're changing.
- During UAT (User Acceptance Testing), check that a change, like a forecast update, correctly flows through the whole chain — forecast to supply plan to purchase order to DC replenishment — not just that it saved on one screen.
- When troubleshooting a live issue ("restaurant didn't get its delivery"), trace backward through the chain: was it a shipping problem, a DC pick shortage, a supply plan gap, or a bad forecast?
- Write specs that state which location and which step a change affects, so downstream teams aren't caught off guard.

## Common interview/workplace questions

1. **"Walk me through how a product moves from raw material to a restaurant."** — Use Plan/Source/Make/Deliver/Return, and give a real example (potatoes to frozen fries to DC to restaurant).
2. **"What's the bullwhip effect and how do you mitigate it?"** — Small demand changes get amplified moving upstream. Fix it with better data sharing, shorter lead times, and shared forecasting.
3. **"If a restaurant runs out of a product, how would you investigate?"** — Work backward through transportation, DC inventory, supply plan, and forecast accuracy.
4. **"How does S&OP tie the functional pieces together?"** — It's the monthly cycle that lines up demand, supply, and money across all locations.
5. **"What's the difference between push and pull replenishment, and where would you use each?"** — Push for promo/forecast-driven stock, pull for steady, demand-based replenishment.
6. **"How would you scope a project that touches multiple systems (ERP, WMS, planning tool)?"** — Map the data flow and who's affected before writing specs.
7. **"What's cost-to-serve and why does it matter more than just unit cost?"** — It's the total cost, including freight, handling, and holding inventory.

## Summary

The end-to-end supply chain is a loop: Plan-Source-Make-Deliver-Return. Every topic you study next zooms into one link in that loop. Keep the whole map in your head — that's what separates an analyst who can only configure a screen from one who can actually figure out why the business is struggling.

## Related Topics

- [Demand Planning](02-Demand-Planning.md)
- [Supply Planning](04-Supply-Planning.md)
- [Sales and Operations Planning](13-Sales-and-Operations-Planning.md)
- [Integrated Business Planning](14-Integrated-Business-Planning.md)
- [Distribution Network](11-Distribution-Network.md)
- [Enterprise Systems](17-Enterprise-Systems.md)
- [Supply Chain Glossary](21-Supply-Chain-Glossary.md)
