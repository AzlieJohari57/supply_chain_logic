# Transportation

## Overview

Transportation is the physical movement of product between every point in the supply chain — plant to DC, DC to DC, and most visibly, DC to restaurant. In a HAVI-style QSR distribution model, transportation is often the single biggest cost that a company can actually control in getting product delivered. It's also the most visible part of the operation to customers: a late truck means a restaurant manager scrambling to figure out how to serve breakfast without buns. For Solution Analysts, Transportation is where route planning, carrier data, delivery times, and real-time tracking systems all come together, and where cost, service, and rules (like driver hours-of-service laws) constantly pull against each other.

Unlike warehousing, which mostly happens inside one building, transportation spans multiple companies (carriers, brokers, the shipper) and multiple systems that don't always talk to each other well. A big part of the analyst's job here is checking what the TMS (Transportation Management System — the software that plans and tracks freight) says should happen against what tracking devices, carrier data, and visibility platforms report actually happened.

## Why this matters

Restaurants get deliveries daily or several times a week, with almost no backroom storage space. A McDonald's location doesn't have a warehouse — it has a walk-in cooler and freezer sized for just a few days of product. That means a missed or late delivery causes problems almost immediately: menu items pulled from the board, emergency transfers from nearby stores, or in the worst case, a closed dining room. Transportation reliability isn't just a nice KPI to track here — it's close to a life-support function for whether the restaurant can open and run that day.

## Business problem being solved

Transportation answers: **how do we move the right product, in the right condition, to the right place, at the right time, at the lowest total cost — while following safety rules and keeping full visibility of the shipment?**

The tension is between cutting cost (fuller trucks, longer routes, fewer stops) and keeping service reliable (tight, restaurant-specific delivery windows, short transit time for perishables). Add legal rules (driver hours-of-service), temperature rules for cold chain freight, and the challenge of coordinating outside carriers who have their own networks and priorities, and route/load planning becomes a genuinely hard problem to solve well.

## Business objectives

- **On-time, in-full (OTIF) delivery** — did the right amount arrive at the right time?
- **Freight cost minimization** — through fuller loads, picking the right shipping mode, and managing carrier rates.
- **Temperature/quality integrity in transit** — especially critical for frozen and chilled QSR product.
- **Asset/capacity utilization** — making the most of trailer space and weight per trip.
- **Regulatory compliance** — hours-of-service (HOS) rules, weight limits, food safety transport rules (like the FSMA Sanitary Transportation rule in the U.S.).
- **Visibility and exception management** — knowing where every load is, and catching delays before they turn into store-level problems.

## Where this fits in the end-to-end supply chain

Transportation connects every physical point: inbound freight from suppliers to plants, plant to DC, DC to DC (lateral/replenishment moves), and the final, highest-stakes leg — DC to restaurant. This is often called last-mile or final-mile delivery, even though it's a business delivery, not a home delivery.

```mermaid
flowchart LR
    A[Supplier] -->|Inbound Freight| B[Manufacturing Plant]
    B -->|Outbound Freight| C[Distribution Center]
    C -->|Lateral/Replenishment| C2[Other DC]
    C -->|Last-Mile Delivery| D[Restaurant / Store]
    subgraph TMS[Transportation Management]
        E[Load Planning]
        F[Carrier Selection]
        G[Routing & Scheduling]
        H[Visibility & Tracking]
    end
    E --> C
    F --> C
    G --> D
    H -.monitors.-> B
    H -.monitors.-> C
    H -.monitors.-> D
```

## Stakeholders involved

- **Transportation/Logistics Managers** — own carrier relationships, network design, and cost performance.
- **Dispatchers/Route Planners** — build daily routes and load plans, assign carriers/drivers.
- **Carriers (Private Fleet, Common/Contract Carriers, Brokers)** — actually move the freight.
- **DC Operations** — must have loads ready to meet scheduled truck departures (closely tied to [Warehouse Operations](09-Warehouse-Operations.md)).
- **Restaurant Operations / Store Managers** — receive deliveries and are the first to notice a problem.
- **Freight Procurement/Sourcing** — negotiates carrier rates and contracts (closely tied to [Procurement](07-Procurement.md)).
- **Compliance/Safety teams** — monitor hours-of-service, food safety transport rules, and driver safety.
- **Solution Analysts** — set up and maintain the TMS, connect visibility platforms, and build performance reports.

## Inputs

- Outbound orders ready for shipment (from Warehouse Operations)
- Delivery windows/appointments at the destination (restaurant delivery schedules, DC dock schedules)
- Carrier rate tables and contracts
- Vehicle/trailer capacity and equipment type (reefer — a refrigerated trailer — vs. dry van)
- Distance/routing data and traffic/weather conditions
- Regulatory limits (driver hours-of-service, weight limits)
- Real-time GPS tracking data

## Outputs

- Load plans and route assignments
- Bills of lading and shipping manifests
- Carrier tender confirmations and freight bookings
- Real-time shipment tracking/visibility feeds
- Proof of delivery (POD) confirmations
- Freight invoices and freight audit/pay records
- On-time performance and freight cost reports
- Exception/incident reports (delays, temperature problems, damages)

## Common terminology

| Term | Meaning |
|---|---|
| **LTL (Less-Than-Truckload)** | Shipping a partial trailer load, shared with other shippers' freight — usually for smaller shipments. |
| **FTL (Full Truckload)** | A dedicated trailer for one shipper's freight — usually for larger shipments. |
| **Parcel** | Small package shipping (courier-based) — less common for bulk DC-to-restaurant freight but used for small or specialty items. |
| **Intermodal** | Freight moved using both truck and rail (or ship), often for long-haul, less time-sensitive moves to save cost. |
| **Reefer** | A refrigerated trailer — needed for chilled/frozen product transport. |
| **Load Planning/Optimization** | Figuring out how to combine orders into trailers to make the best use of space while still meeting delivery windows. |
| **Routing Guide** | The set order of which carrier and shipping mode to use for a given lane and shipment type. |
| **Carrier Tendering** | Offering a load to a carrier (usually the main carrier first, then backups) for them to accept. |
| **Dock/Delivery Appointment Scheduling** | Setting specific arrival time windows at DCs or restaurants to manage dock and labor capacity. |
| **Detention/Demurrage** | Fees charged when a truck is held at a dock past the agreed free time, often due to loading/unloading delays. |
| **Proof of Delivery (POD)** | A record confirming a shipment was delivered, often with a signature or scan. |
| **Freight Audit & Pay** | Checking carrier invoices against contracted rates before paying them. |
| **Hours-of-Service (HOS)** | Legal limits on how long a driver can work before a required rest, which directly limits what routes are possible. |
| **Visibility Platform** | Real-time shipment tracking tools (like project44 or FourKites) that give ETA updates and delay alerts. |
| **Backhaul** | Using a truck's return trip (which would otherwise be empty) to carry freight, making better use of the truck. |

## Important KPIs

- **On-Time Delivery (OTD) / On-Time-In-Full (OTIF) %** — the headline service metric, tracked at both DC-to-DC and last-mile levels.
- **Freight Cost per Case/Mile/Unit** — core cost efficiency metric.
- **Trailer Cube/Weight Utilization %** — how efficiently truck space is used.
- **Detention Time/Cost** — hours and dollars lost to loading/unloading delays past the free time.
- **Temperature Compliance in Transit %** — critical for cold chain integrity.
- **Claims/Damage Rate** — freight damaged or lost in transit as a % of shipments.
- **Carrier Scorecard Metrics** — on-time pickup, on-time delivery, tender acceptance rate, tracked by carrier.
- **Empty Miles %** — miles driven without paying freight — a key cost and sustainability metric.
- **Freight Audit Accuracy** — % of carrier invoices matching contracted rates without issues.

## Common business decisions

- **Mode selection**: FTL vs. LTL vs. intermodal, based on volume, urgency, and cost — for example, a full truckload direct to a large DC vs. combining several small restaurant orders via LTL.
- **Carrier selection and routing guide design**: which carrier gets first choice on a lane, and what the backup order looks like when the main carrier can't cover a load.
- **Delivery frequency vs. cost tradeoff**: daily restaurant delivery (higher service, higher cost) vs. delivery three times a week (lower cost, needs more buffer stock at the restaurant).
- **Private fleet vs. outsourced carrier**: whether to invest in and run a dedicated fleet for core routes, or rely on contract carriers for flexibility.
- **Load consolidation strategy**: combining frozen, chilled, and ambient product on one multi-temperature trailer to serve a restaurant efficiently, vs. running separate trucks for each temperature.
- **Appointment scheduling policy**: how strictly to enforce delivery windows at DCs and restaurants, balancing dock/labor efficiency against carrier flexibility.
- **Exception response**: when a load is delayed, choosing between rushing it (air freight, dedicated truck) or accepting the delay and telling the restaurant a new ETA.

## Real-world examples

- **Multi-temperature last-mile delivery**: A single truck delivering to a McDonald's location often carries frozen (patties, fries), chilled (dairy, produce), and ambient (paper goods, condiments) product at the same time, using a trailer with separate temperature zones. The load plan has to set the unloading order so frozen product isn't the last thing off the truck on a hot day.
- **Carrier tendering cascade**: A load first goes to the primary contracted carrier for that lane. If they turn it down (not enough capacity), the TMS automatically offers it to the next carrier in the routing guide. If that fails too, the load may go to the open spot market at a higher price. This chain of events is a common area analysts look into when freight costs spike unexpectedly in a given week.
- **Detention at a congested DC**: A carrier's truck sits at a DC dock for three hours waiting to be loaded because the shift is short-staffed. The carrier bills a detention fee, and Transportation and DC Operations have to sort out who's responsible and whether the appointment scheduling process needs fixing.
- **Weather-driven rerouting**: A winter storm shuts down the main highway between a DC and a group of restaurants. Dispatch has to reroute trucks, which may use up a driver's remaining legal driving hours, forcing a relay or overnight stop. Visibility platforms like project44 or FourKites become critical for warning restaurant staff about the delay ahead of time.
- **Freight audit catching a billing error**: A freight audit and pay process flags that a carrier billed a fuel surcharge rate that doesn't match the contract. A small gap per shipment, multiplied across thousands of shipments, becomes real money recovered.

## Enterprise systems involved

- **Oracle Transportation Management (OTM)** — a widely used TMS for load planning, carrier management, and freight settlement.
- **Blue Yonder TMS** — another major TMS platform, often used alongside Blue Yonder's broader planning tools.
- **SAP TM (Transportation Management)** — used where the company standardizes on SAP for connected order-to-delivery processes.
- **project44 / FourKites** — real-time freight visibility platforms giving ETA predictions, delay alerts, and multi-carrier tracking.
- **Telematics/GPS systems** — in-cab or trailer-mounted devices that track location and, for reefers, temperature.
- **EDI** — used for load tenders (204), shipment status (214), and invoices (210) exchanged with carriers.
- **Yard Management Systems (YMS)** — coordinate trailer movement at DC yards, closely linked with Warehouse Operations.
- **Freight Audit & Pay platforms** — check carrier invoices against contract rates before payment.
- **Power BI / Tableau** — carrier scorecards, freight cost, and on-time performance dashboards.

## Data flow

```mermaid
sequenceDiagram
    participant WMS as WMS (Load Ready)
    participant TMS as TMS (Oracle OTM/Blue Yonder)
    participant CAR as Carrier
    participant VIS as Visibility Platform (project44/FourKites)
    participant REST as Restaurant/Store
    participant FAP as Freight Audit & Pay

    WMS->>TMS: Load ready notification
    TMS->>TMS: Load plan & routing guide selection
    TMS->>CAR: Load tender (EDI 204)
    CAR-->>TMS: Tender accept/reject
    CAR->>VIS: GPS/telematics feed (in-transit)
    VIS->>REST: Proactive ETA / delay alert
    CAR->>REST: Physical delivery
    REST->>TMS: Proof of delivery (POD)
    CAR->>FAP: Freight invoice
    FAP->>FAP: Audit invoice vs. contracted rate
    FAP->>TMS: Approved payment / discrepancy flag
```

## Common challenges

- **Fragmented carrier system integration**: not every carrier, especially smaller regional ones, has strong EDI or system connections, leading to manual status updates and visibility gaps.
- **Appointment scheduling conflicts**: DC dock capacity and restaurant delivery windows don't always line up cleanly with the best route order, forcing tradeoffs between efficiency and service.
- **Temperature excursion detection lag**: a reefer unit failure mid-trip may not be caught until delivery unless temperature sensors are actively monitored with alerts.
- **Hours-of-service limits vs. delivery windows**: driver legal limits can make a "perfect" route on paper actually impossible to run, especially during weather problems or peak season.
- **Freight cost volatility**: fuel prices, seasonal capacity crunches (like produce season competing for reefer trailers), and spot market price spikes make budgeting and carrier deals an ongoing challenge.
- **Data reconciliation across systems**: TMS planned data, tracking device data, and carrier-reported status don't always agree, and analysts often have to decide which source to trust for a given number.
- **Multi-stop route complexity**: last-mile QSR delivery often means multi-stop routes serving many restaurants per trip, so a single delay cascades into lateness for every stop after it.

## Best practices

- Keep a clearly defined, regularly reviewed routing guide (main/backup carrier order per lane) instead of defaulting to the spot market, which costs more and is less reliable.
- Connect visibility platforms deeply enough that delay alerts trigger a call to the restaurant before the delivery is actually late, not after.
- Build multi-temperature load planning that accounts for unloading order, not just which compartment product sits in, to keep frozen/chilled product in the right temperature range longer during multi-stop delivery.
- Track detention and appointment compliance jointly between Transportation and DC Operations. Treating it as a shared metric stops finger-pointing and drives real fixes (like adjusting labor scheduling to meet appointment windows).
- Regularly audit freight invoices against contracted rates. Freight audit & pay processes routinely catch cost recovery chances that are otherwise invisible shipment by shipment.
- Use route optimization tools that account for hours-of-service rules, not just distance/time, to avoid routes that look efficient on paper but aren't actually possible to drive.

## How a Solution Analyst interacts with this topic

- **TMS configuration**: setting up routing guides, carrier rate tables, and lane-level rules in Oracle OTM, Blue Yonder TMS, or SAP TM.
- **Requirements gathering**: working with dispatch and transportation managers to turn a network change (new DC, new restaurant cluster, new carrier contract) into system setup needs.
- **Data mapping/integration**: mapping EDI transactions (204 load tender, 214 shipment status, 210 invoice) between carrier systems and the TMS; connecting visibility platform feeds like project44/FourKites into internal dashboards.
- **UAT testing**: testing load tendering, carrier accept/reject workflows, and freight settlement calculations during a TMS upgrade or new carrier onboarding.
- **Troubleshooting discrepancies**: investigating why a carrier's freight invoice doesn't match the contracted rate, or why a shipment's system status doesn't match the visibility platform's reported location.
- **Reporting**: building carrier scorecards and on-time performance dashboards in Power BI/Tableau used in quarterly carrier business reviews.
- **Functional specs**: documenting requirements for features like automated alerts when a shipment's ETA slips past the restaurant's delivery window.
- **Network/cost analysis support**: pulling and analyzing freight cost, utilization, and on-time data to support decisions like renegotiating a lane's carrier contract or changing delivery frequency.

## Common interview/workplace questions

- **"What's the difference between FTL and LTL, and how would you decide which to use for a given shipment?"** — FTL for large, single-shipper volume where a dedicated trailer makes sense; LTL for smaller shipments combined with other freight, trading some transit time/handling for lower cost.
- **"How would you investigate why on-time delivery performance dropped for a specific carrier last month?"** — Pull carrier scorecard data, check for changes in tender rejection rate, look at detention/appointment compliance, and check against known disruptions (weather, capacity crunch).
- **"How does a TMS decide which carrier to tender a load to?"** — Explain the routing guide idea: a set primary/backup carrier order per lane, falling back to the spot market if all contracted carriers decline.
- **"Why is temperature monitoring in transit especially critical for QSR/food distribution, and how is it typically tracked?"** — Explain reefer sensors, alert thresholds, and how cold chain integrity ties to food safety.
- **"What's detention, and why does it matter to both the carrier and the shipper?"** — Fees for holding a truck past free time at a dock; it raises carrier cost (and future rates) and signals a DC efficiency problem if it happens often.
- **"How would you approach reconciling a freight invoice that doesn't match what the TMS calculated?"** — Compare contracted rate, extra charges (fuel surcharge, detention), and shipment weight/mileage data between the TMS and the invoice, then use freight audit & pay processes.
- **"What tradeoffs come with increasing restaurant delivery frequency from three times a week to daily?"** — Higher service level and less inventory buffer needed at the restaurant, but higher transportation cost and harder route/labor planning.
- **"How do visibility platforms like project44 or FourKites add value beyond what a TMS already provides?"** — Real-time, often multi-carrier tracking and predictive ETA data that lets teams act on problems early instead of just reacting to status checks.

## Summary

Transportation is the connective tissue of the supply chain — it's where cost, service reliability, rules, and product quality all have to be balanced at once, often across systems and companies that don't share one single source of truth. For a Solution Analyst, this domain means working daily in the TMS, EDI connections, and visibility platforms, and being the person who can explain why a truck was late, why a freight invoice doesn't match the contract, or how a routing guide decision affects cost and service across the network.

## Related Topics

- [Warehouse Operations](09-Warehouse-Operations.md)
- [Cold Chain Logistics](12-Cold-Chain-Logistics.md)
- [Distribution Network](11-Distribution-Network.md)
- [Procurement](07-Procurement.md)
- [Supply Chain KPIs](18-Supply-Chain-KPIs.md)
- [Enterprise Systems](17-Enterprise-Systems.md)
