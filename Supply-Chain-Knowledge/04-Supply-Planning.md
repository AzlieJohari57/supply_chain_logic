# Supply Planning

## Overview

Supply Planning is where the agreed demand number stops being just a forecast and becomes a real commitment: which plant makes what, how much raw material to order, which DC (distribution center) gets how much stock, and — most importantly — what happens when there isn't enough supply to cover everything demand wants. If Demand Planning answers "what do we think will sell," Supply Planning answers "how do we actually get it there, given real limits like plant capacity, supplier lead times, and truck availability."

This is where planning meets the real world. A forecast might say the business needs 50,000 cases of a new sandwich in launch week one. Supply Planning figures out whether the factory's production line can actually make that many, whether there's enough bun supply from the bakery, and whether there are enough refrigerated trucks to move it. If not, it decides who gets short-changed first.

## Why this matters

Supply Planning is where the business finds out if its plans are actually doable. Demand Planning can produce a great, well-thought-out forecast, but if Supply Planning can't turn it into a workable production and delivery plan, that forecast is just a wish. For a company like HAVI, serving hundreds of restaurants from a handful of DCs, a poorly run supply plan doesn't just mean "some inventory numbers are a bit off." It means specific restaurants running out of a core menu item during a Friday dinner rush — highly visible, upsetting to franchise owners, and a direct hit to revenue.

## Business problem being solved

Supply Planning solves the problem of **turning a demand number into a workable, realistic, cost-effective plan for production, buying, and delivery**. It also makes clear, defensible trade-off calls when supply can't fully cover demand, which happens more often than people outside supply chain realize.

It also answers a question Demand Planning can't: "given everything we know about our plants, suppliers, and network, can we actually deliver what's being asked — and if not, who do we prioritize?"

## Business objectives

- Build a workable **Master Production Schedule (MPS)** — the detailed plan of what plants will actually make.
- Run **MRP (Material Requirements Planning)** to make sure raw materials and packaging arrive in time for production.
- Do **capacity planning** to spot and fix bottlenecks before they turn into missed shipments.
- Plan supply across the whole network of plants and DCs to find the lowest-cost workable plan (**network supply planning**).
- Make clear, upfront **allocation decisions** when supply is limited, instead of just serving whoever asks first.
- Balance **service level against inventory cost** — don't chase a perfect fill rate at any cost.

## Where this fits in the end-to-end supply chain

Supply Planning is the hinge between the demand side of Plan and the execution side of Source/Make/Deliver. It takes the consensus demand plan and produces the instructions that Procurement, Manufacturing, and Distribution actually follow.

```mermaid
flowchart TD
    A[Consensus Demand Plan] --> B[Unconstrained Supply Plan]
    B --> C{Capacity &<br/>Material Check}
    C -->|Feasible| D[Master Production Schedule - MPS]
    C -->|Constrained| E[Allocation Logic:<br/>Prioritize customers/regions]
    E --> D
    D --> F[MRP: Raw Material/<br/>Packaging Requirements]
    F --> G[Procurement: Purchase Orders]
    D --> H[Manufacturing Production Orders]
    H --> I[DC Network Allocation]
    I --> J[Distribution / Transportation]
    J --> K[Restaurant/Store Delivery]
    D -.feasibility feedback.-> L[Demand Planning]
```

Supply Planning is the last step in **Plan** before things cross over into **Source/Make/Deliver** execution. It's also where problems get sent back to Demand Planning — a feedback loop that's often missing in less mature planning teams.

## Stakeholders involved

- **Supply Planning Manager/Analyst** — owns the MPS, MRP runs, and network allocation.
- **Plant/Manufacturing Operations** — shares capacity limits and runs the MPS.
- **Procurement** — places purchase orders that come out of MRP.
- **Distribution/DC Operations** — receives the network allocation decisions.
- **Demand Planning** — gives the demand number and receives feedback on what's doable.
- **S&OP/IBP process owner** — checks the supply plan against money and demand targets each month.
- **Transportation/Logistics** — needs to see planned shipment volumes early to book truck capacity (especially refrigerated trucks) in advance.

## Inputs

- Consensus demand plan (from Demand Planning).
- Current inventory levels across the network (plants, DCs).
- Plant/line capacity data (units per shift, changeover times).
- Supplier lead times and minimum order sizes.
- Bill of Materials (BOM) / recipe data — what raw materials and packaging go into each finished product.
- Existing open purchase orders and production orders.
- Business priority rules (which customers/regions get priority when supply runs short).

## Outputs

- **Master Production Schedule (MPS)** — what to make, where, and when.
- **MRP-generated purchase requisitions/orders** for raw materials and packaging.
- **DC allocation plan** — how much finished stock goes to each distribution location.
- **Capacity utilization reports** that flag bottlenecks.
- **Constrained/allocated demand plan** — feedback to Demand Planning on what's actually achievable.

## Common terminology

- **MPS (Master Production Schedule)** — the detailed plan of how much of each finished product to make, at which plant, in which time period.
- **MRP (Material Requirements Planning)** — the calculation that runs the MPS through the Bill of Materials to figure out raw material and packaging needs and timing.
- **BOM (Bill of Materials)** — the "recipe" listing what parts/ingredients go into a finished product.
- **Capacity planning (Rough-Cut / Detailed)** — checking whether a proposed production plan is actually possible given plant hours, labor, and equipment.
- **Constraint-based planning** — planning that accounts for real bottlenecks (one production line, a limited supplier, limited cold storage) instead of assuming unlimited capacity.
- **Network supply planning** — deciding production and delivery across multiple plants/DCs together, instead of planning each one alone.
- **Allocation** — the rule-based way of splitting limited supply among competing demands (customers, regions, channels) when total demand is more than what's available.
- **Available-to-Promise (ATP) / Capable-to-Promise (CTP)** — the calculation of how much can be promised to a customer order, based on current/planned stock (ATP) or remaining production capacity (CTP).
- **Safety stock / Safety time** — extra inventory or extra lead time built into the plan to absorb forecast error and supply ups and downs.
- **Lead time** — total time from placing a purchase/production order to having the material or product ready.
- **Rough-cut vs. finite scheduling** — rough-cut checks overall capacity is possible; finite scheduling actually sequences production orders on specific lines/shifts.
- **Push vs. pull allocation** — whether DCs are stocked ahead of time based on the plan (push) or pull inventory as they use it up (pull). Most fast-food distribution networks use a mix of both.

## Important KPIs

| KPI | What it measures |
|---|---|
| Plan Attainment | % of the production/supply plan that was actually carried out as planned |
| Capacity Utilization | % of available plant/line capacity used |
| MRP Exception Rate | How often material shortages or timing conflicts get flagged by MRP |
| Fill Rate / Case Fill Rate | % of demand filled from available supply |
| Inventory Turns | How efficiently inventory cycles relative to what it costs to hold |
| Days of Supply | How many days current inventory would last at forecasted demand |
| Allocation Fairness/Accuracy | How well allocation rules matched real business priority during a shortage |

## Common business decisions

- When demand exceeds plant capacity, which products/lines get priority — and does the business add overtime/extra shifts, or accept a shortfall?
- When a key raw material (like a specific cut of beef) is limited, how is finished product allocated across regions — evenly, by strategic account priority, or by whoever has the least stock left?
- Should the network build extra safety stock ahead of a known risky period (holiday volume, hurricane season for Gulf Coast DCs), even though it costs more to hold?
- Is it cheaper overall to produce at a nearby plant with slightly higher costs, or a farther plant with lower costs but a longer, less reliable delivery time?
- When a supply plan can't fully cover the demand plan, does the business tell Demand Planning/Sales about the gap, or try to close it (air freight, overtime, spot-buy raw material) — and how much extra cost is that worth?
- How much extra to build ahead of a plant maintenance shutdown or a known factory capacity cut?

## Real-world examples

- **Constrained allocation during a launch**: A new limited-time menu item sells far above forecast in week one. The factory's line can only make 70% of the newly revised demand. Supply Planning has to choose: split the shortage evenly across all regions, or protect the highest-volume, most visible markets first (giving them full stock while smaller markets take the hit). This decision is usually made together with Sales and Marketing, since either choice carries brand risk.
- **Raw material constraint cascading through MRP**: A poultry supplier has a temporary slowdown. MRP flags a shortage against the planned chicken sandwich schedule two weeks out. Supply Planning either finds an approved backup supplier, shifts production timing, or tells Demand Planning to warn affected restaurants about a temporary substitution.
- **Network optimization trade-off**: A distributor has two plants that can both make a frozen appetizer — one near the East Coast DC network with higher production cost, one in the Midwest with lower cost but 2 extra transit days. Planning software (like Kinaxis or o9) runs the numbers to find the lowest total cost split of production between the two plants, given weekly demand by region.
- **Safety stock decision ahead of a known risk window**: Ahead of hurricane season, a distributor with Gulf Coast DCs raises safety stock of core shelf-stable and frozen items by an extra 3-5 days of cover. This costs more to hold, but it's a deliberate trade-off against the near-certainty of shipping delays in that window.
- **Capacity vs. demand mismatch surfaced back to Demand Planning**: Supply Planning checks the numbers on a national breakfast promo and finds current egg supply contracts can only cover 85% of the forecasted extra demand. This gets raised at the monthly S&OP meeting, forcing a decision: scale back the promo's marketing push, pay a premium for a spot-buy contract, or accept planned stockouts in lower-priority markets.

## Enterprise systems involved

- **SAP ECC/S4HANA (PP/MRP modules)** — the core MRP execution, production order management, and BOM upkeep.
- **SAP IBP for Supply / Response & Supply Planning** — network-level constrained supply planning and allocation.
- **Kinaxis RapidResponse** — fast, constraint-based network supply planning with quick what-if scenarios, heavily used for allocation calls during shortages.
- **o9 Solutions** — combined demand-supply planning with network optimization.
- **Blue Yonder (JDA) Supply Planning/Fulfillment** — allocation and replenishment planning widely used in retail/fast-food distribution.
- **Oracle SCM Cloud** — MRP, production scheduling, and supply planning for companies on an Oracle ERP system.
- **Manhattan Associates** — sometimes involved where DC allocation connects directly to warehouse execution.
- **Power BI / Tableau** — capacity utilization, plan attainment, and allocation reporting dashboards.

## Data flow

```mermaid
sequenceDiagram
    participant DP as Demand Planning
    participant SP as Supply Planning Engine
    participant Cap as Plant Capacity Data
    participant BOM as BOM/Recipe Master Data
    participant Proc as Procurement
    participant Mfg as Manufacturing
    participant DC as DC Network

    DP->>SP: Consensus demand plan
    SP->>Cap: Check plant/line capacity feasibility
    Cap-->>SP: Feasible or constrained response
    SP->>SP: Generate Master Production Schedule (MPS)
    SP->>BOM: Explode MPS through Bill of Materials (MRP)
    BOM-->>SP: Raw material/packaging requirements
    SP->>Proc: Purchase requisitions
    SP->>Mfg: Production orders
    Mfg->>DC: Finished goods per allocation plan
    SP-->>DP: Constrained plan / feasibility feedback
```

## Common challenges

- **Assuming unlimited capacity** — a supply plan that ignores real plant/line/labor limits looks great on paper and fails in real life. Constraint-based planning tools exist to prevent exactly this.
- **BOM/master data errors** — a wrong or outdated Bill of Materials makes MRP calculate the wrong raw material needs, either over-ordering (waste, costly for perishables) or under-ordering (production stops).
- **Allocation disputes** — when supply is short, every region/account thinks they deserve priority. Without a pre-agreed, written allocation policy, this turns into a political fight every single time.
- **Lead time variability** — supplier lead times that swing (sometimes 2 weeks, sometimes 5) make MRP timing unreliable and force higher safety stock than should be needed.
- **Siloed plant-by-plant planning** — planning each plant/DC on its own instead of as a network misses cheaper, better-service options (like a different plant with spare capacity that could absorb the shortfall).
- **Reacting instead of planning ahead** — finding out about a capacity or material shortage the week it's due to ship, instead of weeks ahead through proper MRP/capacity exception monitoring.
- **Disconnect between demand and supply plans** — if the gap between what demand wants and what supply can deliver isn't clearly communicated to Sales/Marketing/Demand Planning, the business keeps promising things it can't supply.

## Best practices

- Always **run capacity checks (at least rough-cut) before finalizing the MPS** — a plan based only on demand, ignoring real limits, isn't really a plan.
- Set a **pre-agreed allocation policy** (by contract priority, strategic account tier, or days-of-supply-remaining) *before* a shortage happens, not during the crisis.
- Treat **MRP exception messages as a daily/weekly habit**, not an occasional report — the sooner a shortage is caught, the more options remain (alternate supplier, schedule shift).
- Keep **BOM/recipe master data clean and current** — schedule regular checks, especially after product changes or new packaging.
- Use **network-level, constraint-based planning tools** (Kinaxis, o9) instead of planning plants/DCs on their own, to find genuinely lower-cost, workable plans.
- Build a **feedback loop** into the demand-supply cycle so unconstrained demand plans get checked against real supply before Sales/Marketing makes outside promises.

## How a Solution Analyst interacts with this topic

- **Configuring MRP/MPS parameters**: setting planning time fences, lot-sizing rules, and safety stock/safety time settings in the ERP or planning tool per item/plant.
- **Master data stewardship**: keeping and checking BOM/recipe records, plant capacity data, and supplier lead time data. Errors here are one of the most common causes of "the supply plan doesn't make sense" tickets.
- **Building allocation logic**: turning business-agreed allocation rules (like proportional-by-forecast-share, or priority-tier-based) into system settings, often working closely with the business to formalize what used to be a judgment call.
- **Exception reporting**: building dashboards/reports that surface MRP exceptions (material shortages, capacity conflicts) early enough for planners to act.
- **Scenario/what-if support**: helping supply planners run what-if scenarios (like "what if this plant loses a shift for two weeks") in tools like Kinaxis or o9, and checking the scenario logic reflects real-world limits.
- **UAT testing**: checking that when demand or capacity inputs change, MRP correctly recalculates needs and timing, and that allocation logic splits limited supply as designed.
- **Cross-functional troubleshooting**: when a plant reports "the production order doesn't match what we agreed," tracing whether it's a sync issue between the planning tool and ERP, a BOM mismatch, or an unannounced manual override.
- **Writing specs**: documenting how supply planning logic (allocation rules, safety stock formulas, capacity limits) should behave in the system, for developers to build against.

## Common interview/workplace questions

1. **"What's the difference between MPS and MRP?"** — MPS is the plan for what finished goods to make and when; MRP runs that plan through the BOM to figure out raw material/component needs and timing.
2. **"How would you handle a situation where demand exceeds available production capacity?"** — Explain capacity/constraint checks, a pre-agreed allocation policy, and raising it to S&OP for a business call (expedite, accept shortfall, or scale back demand).
3. **"What is Available-to-Promise and why does it matter?"** — The amount that can be promised to new orders based on current and planned inventory. It stops the business from over-promising to customers/restaurants.
4. **"Describe a time you had to allocate constrained supply. How did you decide?"** — Focus on using a pre-agreed, written policy (priority tiers, even split) rather than a judgment call in the moment.
5. **"What happens when BOM data is wrong, and how would you catch it?"** — Wrong raw material calculations, either over- or under-ordering. Catch it through regular master data checks against actual usage.
6. **"How does network supply planning differ from planning each plant independently?"** — Network planning optimizes production/delivery decisions across multiple locations together, to find lower cost or better service than planning each one alone.
7. **"What's the relationship between safety stock and forecast error?"** — Safety stock buffers against forecast error and supply swings. Higher error or longer/less reliable lead times generally need higher safety stock.
8. **"How would you handle a supplier disruption that threatens a production schedule?"** — Check MRP exception reports, look for a qualified backup supplier, consider a schedule shift, and tell Demand Planning/Sales about the impact as early as possible.

## Summary

Supply Planning is where forecasts run into the real limits of plants, suppliers, and trucks. It turns an agreed demand number into a workable Master Production Schedule and material plan, respects real capacity and supplier limits, and — when supply falls short of demand, which happens more than most people expect — makes clear, defensible allocation calls instead of leaving it to chance. As a Solution Analyst, much of your value here comes from clean master data (BOMs, capacity, lead times) and building the exception visibility and allocation logic that let planners act early instead of firefighting late.

## Related Topics

- [Demand Planning](02-Demand-Planning.md)
- [Forecasting](03-Forecasting.md)
- [Procurement](07-Procurement.md)
- [Manufacturing](08-Manufacturing.md)
- [Inventory Management](05-Inventory-Management.md)
- [Sales and Operations Planning](13-Sales-and-Operations-Planning.md)
- [End-to-End Supply Chain](01-End-to-End-Supply-Chain.md)
