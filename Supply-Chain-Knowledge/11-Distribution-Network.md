# Distribution Network Design

## Overview

Distribution network design means deciding *where* your distribution centers (DCs) sit, *how many* you need, *how big* each one should be, and *which restaurants or customers each one serves*. It's the physical backbone of the supply chain. You can have great demand planning and a well-tuned warehouse system, but if your Denver DC is serving restaurants in Minnesota because that's how an old merger drew the map, you're losing money and service quality every day.

For a company like HAVI, which runs outsourced distribution for large fast-food (QSR) chains, network design isn't a background task — it's the core product. Restaurant chains pay 3PLs (third-party logistics companies) specifically to solve the problem of getting frozen fries, chilled produce, and dry paper goods to thousands of restaurants reliably and cheaply.

This work is project-based, not daily, but it has a huge dollar impact. Redrawing a network for a national account can shift tens of millions of dollars in freight and facility costs per year.

## Why this matters

Freight and facility costs are usually the second- or third-biggest cost for a restaurant supply chain, behind cost of goods and close to labor. Network decisions are hard to undo. You don't move a 300,000-square-foot frozen DC on a whim, and a 7-year lease or a union labor deal locks in costs for years.

Get the network wrong, and you overpay on freight lanes, run half-empty trucks, or miss delivery windows until the next redesign — usually 3-5 years away. Compare that to a forecasting model, which you can retune next week. You can't retune a DC location next week. That's why network design gets treated like a major capital investment decision — because it is one.

## Business problem being solved

Distribution network design answers one question: **given the demand (restaurants, volumes, order frequency, product mix), what's the cheapest way to move product from suppliers to restaurants while still meeting service needs?**

"Cheapest" is a balancing act, not one simple number. It's the sum of:
- Inbound freight (plant/supplier to DC)
- Facility costs (lease, labor, utilities, refrigeration)
- Outbound/last-mile freight (DC to restaurant)
- Inventory carrying cost (more DCs means more safety stock spread around)
- Cost of service failures (stockouts, late deliveries, waste)

One giant DC keeps facility costs and inventory low but drives up outbound freight and risks poor service for far-away restaurants. Fifty small local DCs cut outbound freight but blow up facility costs and spread inventory too thin. Network design is finding the right balance for your actual costs and service needs — not just following a rule like "5 DCs is best practice."

## Business objectives

- Keep total delivered cost (inbound + facility + outbound + inventory) as low as possible while still meeting service promises
- Guarantee safe, on-time delivery windows to every restaurant — a QSR chain can't accept "sometime this week"
- Build a network that can handle disruption — relying on one DC for a whole market is risky
- Support growth without a full redesign every time the customer opens 50 new restaurants
- Size facilities to real volume, not wishful thinking, so you avoid both overbuilt costs and DCs too small to keep up
- Support the customer's menu changes (like a new all-day breakfast program) without breaking delivery schedules

## Where this fits in the end-to-end supply chain

Network design comes after demand and supply planning (you need volume and growth numbers to size a network) and before the daily work — warehouse operations, transportation, and inventory management all run *inside* whatever network gets designed.

```mermaid
flowchart LR
    subgraph Upstream["Planning Inputs"]
        DP[Demand Planning] --> ND
        SP[Supply Planning] --> ND
        MA["Growth Plans<br/>(new restaurant openings)"] --> ND
    end

    subgraph Design["Network Design"]
        ND[Distribution Network Design]
    end

    subgraph Downstream["Network Execution"]
        ND --> WM[Warehouse Operations]
        ND --> TR[Transportation]
        ND --> IM[Inventory Management]
        ND --> RP[Replenishment]
    end

    subgraph Physical["Physical Flow"]
        PL[Plants/Suppliers] -->|Inbound freight| RDC[Regional Distribution Centers]
        RDC -->|Linehaul| LDC[Local/Cross-Dock DCs]
        LDC -->|Last-mile delivery| REST[Restaurants]
    end

    ND -.defines nodes and lanes.-> Physical
```

A typical multi-level network for a national QSR account works like this: plants and co-packers feed a small number of large **Regional Distribution Centers (RDCs)**. RDCs either deliver straight to restaurants or feed smaller **local DCs / cross-docks** in far-off or dense markets. Network design decides how many of each you need and what job each one does.

## Stakeholders involved

- **Customer supply chain leadership (e.g., a QSR chain's VP of Distribution)** — sets service requirements and signs off on major changes, since it affects the brand's promise to customers
- **3PL/HAVI network design team** — runs the models and builds the business case
- **Transportation/carrier management** — checks that lanes are workable given driver hours and carrier capacity
- **Real estate / facilities** — finds and evaluates buildings, negotiates leases
- **Finance** — builds the cost case, checks return on investment and payback period
- **Labor relations / HR** — checks the local labor market, union contracts, and wages for a candidate DC location
- **Warehouse operations leadership** — will run whatever facility gets picked, so their input on workability matters
- **IT/Enterprise systems** — sets up the warehouse, transport, and ERP systems for new locations
- **Solution Analysts** — build and check the data (volumes, lanes, costs) that feeds the network model, and often turn the model's output into an executable plan

## Inputs

- Restaurant order history (volume, frequency, patterns) split by product type (frozen, chilled, ambient/dry, paper goods)
- SKU-level cube/weight data (how much space and weight each case takes — key for truck loads and facility sizing)
- Current facility list: locations, capacity, lease terms, expiration dates
- Freight rate data (inbound rates from suppliers, outbound rates to restaurant markets)
- Restaurant location list with growth/closure plans (new stores opening, markets being exited)
- Service requirements (delivery frequency and windows, e.g. "every restaurant gets 2-3 deliveries a week within a 2-hour window")
- Labor cost and availability by candidate market
- Real estate availability and cost by candidate market
- Supplier/plant/co-packer locations

## Outputs

- A recommended network: number of DCs, locations, sizes (square feet, dock doors, freezer/cooler/dry split)
- Restaurant-to-DC assignments (a "catchment" or service area map)
- Projected total cost under the new network versus today
- A transition plan (phased opening, closing, or resizing of facilities)
- A business case with costs, savings, payback period, and risks
- Updated master data: DC-to-restaurant assignments for the transport/warehouse/ERP systems
- Lane-level freight volume forecasts for transportation to use in carrier contract talks

## Common terminology

- **RDC (Regional Distribution Center)** — a larger, often multi-temperature facility that serves a wide area, usually receiving from plants/suppliers and either delivering direct to restaurants or feeding smaller local DCs
- **Cross-dock** — a facility where inbound freight gets unloaded and immediately loaded onto outbound trucks with little or no storage; used to combine freight and shorten the last leg without holding inventory
- **Hub-and-spoke** — a network shape where a central hub collects and resends volume to smaller spokes, trading some transit time for lower total shipping cost
- **Point-to-point** — shipping straight from origin to destination with no stop in between; faster, but only efficient at scale when volumes fill trucks
- **Catchment area / service area** — the group of restaurants assigned to a given DC
- **Center of gravity analysis** — a method that finds the volume-weighted middle point of demand to suggest the best facility location
- **Multi-echelon network** — a network with more than one layer of distribution points (e.g., plant to RDC to local DC to restaurant)
- **Greenfield vs. brownfield analysis** — greenfield means ignoring existing facilities and asking "where should it be" from scratch; brownfield means working within or around what already exists
- **Network optimization model** — a math model (often "mixed-integer linear programming") that finds the lowest-cost mix of facility locations and flows given the constraints
- **Split delivery / split load** — when a restaurant's order comes from more than one DC because no single facility carries the full range of temperatures/products it needs
- **Density** — volume per unit of area; dense urban markets support smaller, more numerous DCs, while sparse rural markets often need longer hauls from one bigger DC
- **Drive-time / service radius constraint** — a hard limit (e.g., no restaurant more than a 4-hour drive from its DC) built into the model so the answer is actually deliverable, not just cheap on paper

## Important KPIs

- **Total landed cost per case** — the blended cost of getting one case from plant to restaurant door; the main scorecard for a network
- **DC utilization rate** — actual use versus capacity; low utilization for a long time means a facility is oversized or in the wrong place
- **Outbound freight cost per case / per mile** — tracks last-mile efficiency
- **On-time, in-full (OTIF) delivery rate** — network design drives this directly; too few DCs or bad restaurant assignments show up here
- **Miles per delivery / average lane length** — a sign of network efficiency; a rising average lane length is often the first clue a network no longer matches where restaurants actually are
- **Cost per delivery** — combines stop density, truck fill, and lane length
- **Network service coverage %** — the share of restaurants served within the target delivery window/frequency
- **Facility fixed cost as % of revenue/volume** — shows whether facility footprint is growing at the right pace
- **Truck cube/weight fill rate** — poorly drawn networks often show low fill rates because lanes don't match natural volume groupings

## Common business decisions

- **Add a new RDC vs. expand an existing one**: is Midwest growth (say, 60 new restaurants) big enough to justify a new $40M facility, or can the existing Chicago RDC absorb it with an expansion?
- **Centralize vs. regionalize**: should ambient/paper goods (long shelf life, easy to combine) run through fewer, bigger DCs, while chilled/fresh product (short shelf life, needs to be close) runs through more, smaller local ones?
- **Direct-to-store vs. cross-dock**: for a remote market with few restaurants, is it cheaper to run a direct long-haul route from the RDC, or build a small cross-dock to combine multiple RDC shipments into local delivery routes?
- **Insourcing vs. outsourcing a DC**: does the 3PL run the facility itself, or hire a regional carrier/warehouse operator where volume doesn't justify a dedicated large facility?
- **Network redesign trigger check**: is rising cost (say, freight cost up 12% a year) caused by rate inflation (a transportation problem) or a network that no longer fits demand (a network design problem)? Getting this wrong wastes an expensive redesign project.
- **M&A integration**: after a merger or acquisition brings in a competitor's DC network, do you run both networks in parallel, fold one into the other, or start fresh?
- **Restaurant reassignment**: when a new restaurant opens near the border of two DC catchments, which DC gets it — pure cost math, or a judgment call about which DC has spare capacity?

## Real-world examples

**Scenario 1 — Growth-driven expansion.** A national burger chain plans 300 new restaurants across the Southeast over three years, many in smaller markets. The existing Atlanta RDC is already near capacity. The Solution Analyst pulls projected volumes by new restaurant location, and the network team runs a center-of-gravity model. The result: a new mid-size RDC near Charlotte would cut average outbound distance by 35% for new stores and relieve Atlanta. The business case has to weigh the new facility's cost against five more years of an overloaded Atlanta DC running weekend overtime and rush shipping to reach far-off stores.

**Scenario 2 — Cost-driven redesign trigger.** A chain's finance team notices that distribution cost per case rose 18% over two years, well above the roughly 7% freight rate inflation. Investigation shows the network never changed, even though 200 restaurants closed in the Rust Belt and 250 opened in the Sun Belt in the same period. The network no longer matches where restaurants actually are, so lanes are getting longer. This is a classic redesign trigger: not one bad decision, but demand shifting faster than the network did.

**Scenario 3 — Multi-temperature tradeoff.** A chain wants to add a new frozen dessert to every restaurant. The existing ambient-only cross-docks in smaller markets can't handle frozen SKUs. The network team weighs retrofitting those cross-docks with freezers (costly, slower) against running frozen product on a separate route through the nearest RDC that already has freezer space (faster to launch, but adds a second truck per delivery, raising cost per case).

**Scenario 4 — M&A consolidation.** Two mid-size chains that both use 3PLs merge. Chain A has 6 RDCs; Chain B has 4, with a lot of overlap in the Southeast. A greenfield model treats both restaurant bases as one demand set and ignores existing facilities, to find the ideal footprint. Then a brownfield pass adds in real leases, remaining lease time, and exit costs to find the realistic path — which often means keeping a "worse" facility running for two more years, because breaking its lease early costs more than the inefficiency of keeping it.

## Enterprise systems involved

- **Network design/optimization software** — Coupa Supply Chain Guru (formerly LLamasoft), AIMMS, Optilogic, or similar tools used to run scenarios and find the best network
- **SAP / Oracle ERP** — master data for facilities, cost centers, and financial reporting on network performance
- **Blue Yonder (JDA) or similar planning suites** — for inventory strategy tied to the chosen network
- **TMS (Transportation Management System)** — e.g., Oracle Transportation Management, Blue Yonder TMS, MercuryGate — used to model and later run the lanes the network design sets up
- **WMS (Warehouse Management System)** — Manhattan Associates, Blue Yonder WMS — needs setup for any new facility
- **GIS/mapping tools** — for mapping catchment areas and drive times
- **Power BI / Tableau** — dashboards for tracking network performance after go-live (cost per case by DC, utilization, lane length trends)
- **EDI systems** — restaurant order data and supplier shipment notices need to route correctly once DC assignments change

## Data flow

```mermaid
flowchart TD
    A[Restaurant Order & POS History] --> B[Volume Aggregation by Region/SKU Category]
    C[Freight Rate Tables] --> D[Network Optimization Model]
    E[Facility Cost & Capacity Data] --> D
    B --> D
    F[Growth/Closure Pipeline] --> D
    D --> G{Scenario Comparison}
    G --> H[Recommended Network Topology]
    H --> I[Restaurant-to-DC Assignment Table]
    I --> J[Master Data Update: ERP/TMS/WMS]
    J --> K[Transportation Lane Setup]
    J --> L[Warehouse Facility Activation]
    H --> M[Business Case & Finance Approval]
    M --> J
```

The key hand-off is between the **model's output** (a suggested network) and the **master data** (the actual restaurant-to-DC table every downstream system relies on). A Solution Analyst often sits right at that hand-off, turning the model's suggestion into real records systems can use.

## Common challenges

- **A model answer that looks good on paper but can't be built** — an optimization model might suggest a location with no available real estate, no labor market, or one that breaks a drive-time rule the model wasn't set up to respect.
- **Contracts and politics overriding "the math"** — a lease with three years left, a union deal, or a customer relationship in a specific city can force a choice that isn't the cheapest option on paper.
- **Seasonal and promotional spikes** — a network sized for average daily volume can fall badly short during a promotion (say, a new limited-time item causing a 40% volume spike) or a holiday rush.
- **Bad data on restaurant locations and volumes** — old addresses, closed restaurants still on the assignment table, or volume history that ignores a recent menu change can throw off a model's suggestion.
- **Multi-temperature complexity** — a "restaurant" isn't one demand point, it's three (frozen, chilled, ambient), each possibly served by a different facility or route. Network models have to handle this instead of treating everything as one product.
- **Transition risk** — switching from an old network to a new one while restaurants still need daily deliveries requires a careful, phased rollout. You can't flip a live food distribution network overnight without real service risk.
- **Sticking with old decisions** — teams sometimes resist closing an underperforming DC for emotional reasons ("we just renovated it") instead of looking clearly at the total cost.

## Best practices

- Always check a model's suggestion against real-world limits (labor, real estate, drive-time, union rules) before presenting it — a "perfect" network that can't be built is useless.
- Model several demand scenarios (base, growth, downside) instead of one fixed forecast — restaurant chains' growth plans shift, and a network built for one forecast ages badly.
- Treat frozen, chilled, and ambient as separate sub-networks that share infrastructure where it makes sense, instead of forcing one design to fit all three.
- Review the network on a regular schedule (not just when something breaks) — a light check every 12-18 months catches demand shifts before they become a crisis.
- Plan the transition with as much care as the design itself; a great design poorly rolled out damages restaurant trust fast.
- Keep restaurant-to-DC assignment data accurate and easy to audit — many service failures trace back to a stale assignment record, not a bad network decision.

## How a Solution Analyst interacts with this topic

A Solution Analyst rarely runs the optimization model themselves (that's usually a specialized network engineer's job), but is closely involved in the surrounding work:

- **Requirements gathering**: talking with the customer's supply chain team to pin down service needs (delivery frequency, time windows, temperature rules) that become hard limits in the model
- **Data mapping and preparation**: pulling and cleaning restaurant volume history, SKU cube/weight data, and facility data from ERP/WMS systems into the format the modeling tool needs
- **Data validation**: checking that a proposed restaurant-to-DC change doesn't leave a restaurant unassigned, assign one restaurant twice, or send it to a DC that can't handle its temperature needs
- **Master data configuration**: once a decision is approved, updating restaurant-to-DC assignments, ship-from logic, and lane records in SAP/TMS/WMS so orders route correctly
- **UAT testing**: running test orders through the reconfigured system to confirm a restaurant's order correctly reaches its new DC before go-live
- **Building transition reporting**: tracking cutover progress DC by DC and flagging restaurants that haven't switched over successfully
- **Writing functional specs**: documenting exactly how the new network should be set up in the system for the IT team
- **Troubleshooting post-go-live issues**: when an order shows up assigned to the wrong DC or a lane isn't triggering right in the TMS, tracing it back to a master data or setup error

## Common interview/workplace questions

**Q: Walk me through how you'd decide whether a new DC is justified.**
A: Start with the cost tradeoff. Build a total cost model comparing today's freight/service to a scenario with the new DC, including facility cost, freight savings, and inventory changes. Back it up with volume, growth, and service data, not gut feel. Check the payback period and how sensitive it is to volume assumptions.

**Q: What's the difference between hub-and-spoke and point-to-point distribution, and when would you use each?**
A: Hub-and-spoke combines volume through a central point to save on freight, at the cost of extra handling and time — good for lower-density regions or combining several suppliers. Point-to-point is faster and simpler but only pays off when volume is high enough to fill trucks directly — common in dense urban markets or high-volume single-supplier lanes.

**Q: How would you approach a request to cut distribution cost by 10% without hurting service?**
A: Look first at whether the network still matches demand, then facility utilization, then routing efficiency, before considering something drastic like closing a DC. Diagnose the cause first — don't assume you need a full redesign.

**Q: What data would you need to run a network design study?**
A: Restaurant-level volume and order history by product temperature type, SKU cube/weight, freight rates, facility cost and capacity data, and growth/closure plans. Data quality matters a lot here — a decision this expensive is only as good as the data behind it.

**Q: How do you handle the tradeoff between centralization (fewer, bigger DCs) and proximity (more, smaller DCs)?**
A: It's a cost curve, not a yes/no choice. Model total cost across a range of network sizes and let the data show the best point, while still respecting hard rules like delivery windows. Different product types (ambient vs. chilled) often land in different spots on that curve.

**Q: A model recommends closing a DC the customer feels attached to. How do you handle it?**
A: Show the cost and service data clearly, acknowledge the non-numeric factors, and let the customer make an informed choice. The analyst's job is to make the tradeoff clear, not to force the "optimal" answer over real business concerns.

**Q: How would you check that a model's output can actually be built?**
A: Check the recommended locations against real estate availability, the labor market, drive-time rules, and existing contracts (leases, union agreements) before treating the model's output as final.

**Q: What triggers a network redesign?**
A: Demand shifting (restaurants opening/closing and moving the center of gravity), cost or service getting worse beyond what rate inflation explains, a merger or acquisition, a big menu change, or a lease ending that forces a decision anyway.

## Summary

Distribution network design decides where DCs sit, how many exist, and which restaurants each one serves — a slow-moving, high-cost decision layer. It's a total-cost problem shaped by real-world limits (labor markets, real estate, drive-time, contracts), not pure math. For a 3PL like HAVI serving national restaurant chains, network design is close to the actual product: the promise that frozen, chilled, and ambient product reaches every restaurant reliably at the lowest sustainable cost. Solution Analysts usually don't run the optimization models, but they own the data that feeds them and the master data that makes the decisions real — so a network redesign is only as good as the data behind it.

## Related Topics

- [Transportation](10-Transportation.md)
- [Warehouse Operations](09-Warehouse-Operations.md)
- [Cold Chain Logistics](12-Cold-Chain-Logistics.md)
- [Supply Planning](04-Supply-Planning.md)
- [Master Data](16-Master-Data.md)
- [Supply Chain KPIs](18-Supply-Chain-KPIs.md)
- [End-to-End Supply Chain](01-End-to-End-Supply-Chain.md)
