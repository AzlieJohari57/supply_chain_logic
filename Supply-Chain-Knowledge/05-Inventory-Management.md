# Inventory Management

## Overview

Inventory management is about deciding how much stock to hold, where to hold it, and for how long. The goal is to meet demand without tying up too much cash or wasting product.

It sits between forecasting and replenishment. Forecasting tells you what demand will look like. Inventory management tells you how much buffer stock you need in case that forecast is wrong. Replenishment is the trigger that actually places the order.

Think of a HAVI regional distribution center (RDC) for McDonald's. It might carry 300-400 SKUs (SKU = stock keeping unit, one specific product) — frozen beef patties, paper cups, condiment packets — serving 200-300 restaurants. Inventory management answers questions like: "How many days of frozen fries should we carry if the supplier takes 3 days to deliver and demand jumps 40% during a promotion?" or "What happens if a bun supplier stops production for two days?"

Get this wrong one way, and restaurants run out of stock — no buns means no Big Macs, which hurts the brand and loses sales. Get it wrong the other way, and you have too much frozen inventory sitting in a -10°F warehouse costing money, or worse, expiring and getting thrown away.

## Why this matters

Inventory is one of the biggest costs on a distributor's books. In food service, it's also one of the most perishable. A durable goods distributor can hold slow-moving stock for months. A cold-chain food-service network is racing against shelf-life clocks measured in days or weeks. Every dollar of inventory sitting in a freezer is:

- Cash the company can't use for anything else
- Space that costs money to keep cold
- A clock ticking toward spoilage or expiry
- A bigger risk if there's a product recall (more units means more exposure)

At the same time, holding too little stock causes stockouts. In a fast-food network, a stockout isn't just a lost sale — it can mean a restaurant can't sell a menu item during a promotion that corporate marketing spent millions advertising. That's why inventory management follows clear rules and KPIs (key performance indicators — the numbers used to track success), rather than relying on guesswork.

## Business problem being solved

The core problem is a balancing act under uncertainty. Demand isn't fully predictable, lead times (the time between ordering and receiving goods) aren't fully reliable, and products don't last forever. Inventory management answers:

- How much safety stock (extra buffer stock) do we need per SKU per location to hit a target service level (the percent of demand we can fill without running out)?
- Which SKUs need close, hands-on management, and which can run on simple, automatic rules?
- How do we stop slow-selling items from turning into write-offs (stock we throw away and lose money on)?
- How do we catch aging or soon-to-expire stock before it becomes waste?
- How do we make sure what the system says is on hand matches what's actually in the warehouse (cycle counting)?

## Business objectives

- Hit contracted service levels (often 98.5%-99.5%+ for core items) without over-investing in stock
- Keep total inventory costs low (capital, storage, insurance, spoilage risk)
- Cut write-offs from expired, damaged, or unwanted stock
- Keep inventory accuracy (system count vs. physical count) above a target, usually 98%+
- Free up cash by finding and clearing excess or slow-moving stock
- Support new product launches and promotions without under- or over-stocking

## Where this fits in the end-to-end supply chain

```mermaid
flowchart LR
    A[Demand Planning] --> B[Forecasting]
    B --> C[Supply Planning]
    C --> D[Inventory Management<br/>policy: safety stock,<br/>service level, classification]
    D --> E[Replenishment<br/>reorder triggers, DRP]
    E --> F[Procurement / POs]
    F --> G[Warehouse Operations<br/>receiving, putaway]
    G --> H[Transportation<br/>outbound to stores]
    H --> I[Restaurant / Store]
    D -.sets policy for.-> E
```

Inventory management sets the rules. It doesn't place the order — that's replenishment's job. It decides how much safety stock to hold, what reorder point (the stock level that triggers a new order) to use, what order-up-to level to use, and what service level to target. Get the rules wrong, and every step after it — replenishment triggers, order quantities, warehouse space planning — inherits the mistake.

## Stakeholders involved

- **Inventory Planners / Analysts** — set safety stock numbers, watch for problems, run ABC/XYZ reviews (explained below)
- **Demand Planners** — provide the forecast that inventory rules are built on
- **Supply Planners** — coordinate capacity and lead time assumptions
- **Category/Buyers (Procurement)** — need target stock levels to negotiate with suppliers
- **Warehouse Operations** — physically hold the inventory, run cycle counts, report damage
- **Finance** — cares about inventory value, holding cost, and write-off risk
- **Customer (e.g., McDonald's Supply Chain team)** — sets service level expectations and promotion calendars that drive inventory needs
- **Quality/Food Safety** — sets shelf-life rules, lot tracking, and recall steps
- **IT/Solution teams** — maintain the data and system setup that inventory rules depend on

## Inputs

- Demand forecast (normal baseline plus any promotion boost)
- Supplier lead times and how much they vary
- Service level targets (often set by contract with the customer, e.g., McDonald's)
- Product shelf life / expiry dates
- Current on-hand inventory by location, lot, and status (available, on hold, damaged)
- Historical demand variability (how much demand swings up and down)
- Unit of measure and case-pack setup
- Storage limits (freezer/cooler/dry space)
- Promotion calendar and new product plans

## Outputs

- Safety stock levels by SKU/location
- ABC/XYZ classification per SKU
- Reorder points and order-up-to levels (feeds into replenishment)
- Excess and obsolete inventory reports
- Inventory accuracy and cycle count reports
- Days of supply / days on hand numbers
- Write-off and shrinkage reports
- Inventory value reports for finance

## Common terminology

- **Safety stock** — extra stock held in case demand or lead time is higher than expected
- **Service level** — the chance of not running out of stock during a replenishment cycle (e.g., 99%)
- **Cycle stock** — the normal stock that goes down and gets refilled each order cycle, separate from safety stock
- **ABC classification** — grouping SKUs by how much value or volume they contribute (A = high, C = low)
- **XYZ classification** — grouping SKUs by how steady or unpredictable their demand is (X = steady, Z = erratic)
- **Days of Supply (DOS)** / **Days on Hand (DOH)** — how many days the current stock will last at normal usage
- **FEFO** — First-Expired-First-Out, a picking rule where the oldest-expiring stock ships first (important for perishable goods, unlike FIFO which just uses arrival order)
- **Obsolescence** — stock that can no longer be sold or used, often because a menu item was dropped or changed
- **Shrinkage** — inventory lost to damage, theft, or unexplained gaps
- **Cycle counting** — counting small parts of inventory regularly (instead of one big yearly count) to keep numbers accurate
- **Inventory turns** — how many times stock is sold and replaced over a period
- **Slow-moving / excess inventory** — stock far above what current demand needs
- **Lot/batch tracking** — tracking stock by production batch, so it can be traced if there's a recall

## Important KPIs

- **Case fill rate / service level %** — orders or cases delivered complete and on time
- **Inventory turns** — cost of goods sold divided by average inventory value; higher usually means leaner, more efficient stock
- **Days of Supply (DOS)** — target days by ABC class (e.g., A-items 5-7 days, C-items 14-21 days)
- **Inventory accuracy %** — how often system counts match physical counts
- **Write-off / spoilage rate** — dollar value thrown away as a percent of total throughput
- **Excess & obsolete (E&O) inventory %** — value of slow-moving stock as a percent of total inventory value
- **Carrying cost %** — yearly cost of holding inventory (capital + storage + risk) as a percent of inventory value, often 20-30% in cold chain
- **Stockout frequency/duration** — how often and how long a SKU is unavailable at a location

## Common business decisions

- What service level to target per SKU tier — a core item (buns, patties) usually gets 99%+, while a limited-time sauce might run at 95%
- How much safety stock to hold before a known promotion spike, versus relying on demand forecasting alone
- Whether to write off aging inventory now, or try to move it to another DC or market before it expires
- Whether a SKU should switch from automatic min/max replenishment to manual planner review (for example, after a bad forecast)
- How to plan for a new product with no sales history — often by copying the pattern from a similar existing item
- Whether to hold buffer stock ahead of a known supply risk (like a single supplier's plant shutting down for maintenance)
- How aggressively to clear excess stock (discount it, donate it, destroy it) while respecting brand and food-safety rules

## Real-world examples

**Frozen beef patty safety stock at an RDC.** An RDC serves 250 restaurants. Weekly demand for one patty SKU averages 40,000 cases, with swings of about 6,000 cases up or down. The supplier takes 3 days to deliver, with some variation of half a day. Using a standard safety stock formula at a 99.5% service level:

Safety Stock = z × sqrt((LT × σ_demand²) + (avg_demand² × σ_LT²))

This produces a bigger safety stock number than a "gut feel" guess, because it accounts for both demand swings and delivery-time swings — two risks that are easy to miss if you only think about demand.

**Promotional spike management.** McDonald's runs a Monopoly promotion that lifts demand for certain SKUs (fries, some sandwiches) by 25-40% for six weeks. Inventory management works with demand planning to build this boost into the forecast. They usually carry extra safety stock in the two weeks before launch, because supplier lead times don't shrink just because demand jumps — you can't out-order a 3-day lead time the week the promotion starts.

**Expiry management on dairy-based sauces.** A specialty sauce with a 45-day shelf life sits in an RDC. If days of supply climbs above 20 days at a location where sales are slowing, the inventory analyst flags it. They may move it to a faster-selling DC or push a promotion before it becomes a write-off.

**Slow-moving SKU after a menu delisting.** McDonald's drops a sandwich from the menu. The special bun used only for that item instantly becomes excess stock everywhere. The inventory team has to quickly find the total amount at risk, try to negotiate a return or credit with the supplier, or move the stock to a market where the item is still on the menu.

## Enterprise systems involved

- **SAP ECC / S4HANA (MM/IM modules)** — core inventory data, on-hand balances, movement records, lot/batch tracking
- **SAP IBP (Integrated Business Planning)** or **Blue Yonder Luminate** — tools that calculate safety stock and optimize inventory
- **o9 Solutions / Kinaxis RapidResponse** — tools for optimizing inventory across multiple locations at once (used in more advanced setups)
- **Manhattan Associates WMS** — tracks physical inventory, lots, expiry dates, and cycle counts at the warehouse
- **Power BI / Tableau** — dashboards for planners and leaders to view DOS, E&O, and accuracy
- **EDI 846 (Inventory Inquiry/Advice)** — a standard electronic format for sharing inventory data between trading partners

## Data flow

```mermaid
sequenceDiagram
    participant DP as Demand Planning (forecast)
    participant IM as Inventory Mgmt (policy engine)
    participant WMS as WMS (on-hand, lots)
    participant Repl as Replenishment
    participant ERP as SAP ERP (master data, POs)

    DP->>IM: Statistical + promo forecast
    WMS->>IM: Current on-hand, lot/expiry data
    ERP->>IM: Lead time, case pack, supplier master data
    IM->>IM: Calculate safety stock, ABC/XYZ, reorder point
    IM->>Repl: Publish policy (SS, ROP, order-up-to)
    Repl->>ERP: Generate replenishment order/PO
    WMS->>IM: Cycle count results, expiry alerts
    IM->>ERP: Inventory adjustments, write-off postings
```

## Common challenges

- **Forecast errors carrying into policy errors** — if the demand forecast is consistently off in one direction, the safety stock built from it will be wrong the same way
- **New or limited-time items with no history** — planners must guess based on similar items, and can get both the launch spike and the after-promotion drop wrong
- **Single-source supplier risk** — if there's only one bun or patty supplier, any problem at that plant has no backup elsewhere
- **Case-pack mismatches** — safety stock math is often done per unit, but orders are placed in full cases or pallets, causing rounding errors that lead to over- or under-stock
- **Cold chain space limits** — you can calculate the "ideal" safety stock, but the freezer only has so much room
- **Data delays** — if warehouse on-hand data doesn't sync to the planning system quickly, planners end up working with old numbers
- **Multiple inventory statuses** — quality hold, blocked, and in-transit stock all need to be handled correctly depending on the calculation; getting this wrong quietly breaks every number downstream
- **Shelf-life-adjusted safety stock** — for perishable items, you can't just use the standard formula; safety stock has to be capped at what can realistically sell before it expires
- **Moving excess stock across a network** — shipping stock between DCs to avoid a write-off costs money and time, and sometimes costs more than just writing it off

## Best practices

- Group SKUs with ABC/XYZ and set different service levels and review schedules for each group — don't manage a cheap condiment packet the same way as an expensive beef patty
- Recalculate safety stock regularly (monthly/quarterly) and whenever something changes (before big promotions, after a supplier lead time change)
- Cap safety stock at shelf life for perishables — it should never be more than what can sell before expiry
- Use FEFO (First-Expired-First-Out) picking in the warehouse for anything with a shelf life
- Run ongoing cycle counts (not just one yearly count), focused on high-value or high-risk SKUs
- Set up automatic alerts when days of supply crosses a limit, instead of manually checking every SKU
- Bring procurement in early when a safety stock policy change will affect how suppliers plan orders
- Keep a clear process for excess and obsolete (E&O) stock, with clear rules for when to write it off versus move it elsewhere
- Write down your assumptions (service level target, lead time source, demand variability window) so the policy can be checked later, not a mystery

## How a Solution Analyst interacts with this topic

- **Requirements gathering** — working with the customer (e.g., McDonald's supply chain team) to turn contract service level promises into settings the system can actually use
- **Master data configuration** — setting up or fixing shelf-life values, case-pack/unit conversions, and safety stock settings in SAP or Blue Yonder
- **Building/checking safety stock formulas** — confirming the formula is set up correctly (for example, checking that lead time variability is pulled from the right data source)
- **Data reconciliation** — figuring out why system on-hand doesn't match warehouse on-hand, tracing it back to a missed transaction or timing issue
- **UAT testing** — testing a new inventory tool (like an IBP or o9 rollout) to confirm it produces sensible safety stock numbers before go-live, often by manually recalculating a sample of SKUs to compare
- **Exception reporting and dashboards** — building Power BI/Tableau views for DOS, E&O, and accuracy that planners use every day
- **Root cause analysis** — when a stockout happens, figuring out if it was a forecast miss, a safety stock gap, a late supplier, or a data/system error
- **Cross-functional facilitation** — running the E&O review meeting between planning, procurement, and finance to decide what to do with aging stock

## Common interview/workplace questions

1. **"How would you calculate safety stock for a SKU with variable lead time and variable demand?"** — Explain the formula that combines both demand swings and lead time swings, not just the simple demand-only version.
2. **"A DC is showing 25 days of supply on a product with 21-day shelf life. What do you do?"** — Flag it right away, check the sales trend, consider moving stock to a faster-selling DC or running a promotion, and check if the safety stock policy is wrong for that item's shelf life.
3. **"How do you decide which items get ABC 'A' classification?"** — Usually based on revenue or volume contribution, but also consider how critical the item is — a core menu item might get 'A' treatment even if it's not the highest dollar value, because running out of it hurts the brand.
4. **"System inventory says 500 cases on-hand, but a cycle count finds 460. How do you investigate?"** — Check for transactions that weren't recorded yet, timing differences between the count and the system snapshot, quality holds not reflected, and whether this SKU or location has this problem often (which points to a process issue, not a one-time mistake).
5. **"How would you handle inventory planning for a brand-new item with no sales history?"** — Use a similar existing SKU as a guide, adjust based on marketing's promotion forecast, and watch it closely in the first few weeks so you can correct quickly.
6. **"What's the tradeoff between high service levels and inventory cost?"** — Explain that the relationship isn't straight-line — going from 95% to 99.9% service level needs a lot more safety stock for a small gain, so it should match how critical each SKU is, not be applied evenly across everything.
7. **"How does perishability change inventory management versus a durable goods business?"** — Safety stock is capped by shelf life, FEFO replaces FIFO, expiry needs constant monitoring, and there's much less room for excess stock since it becomes waste, not just extra cost.
8. **"Walk me through how you'd investigate a spike in write-offs at one DC."** — Pull write-off data by SKU and reason code, check if it's tied to one SKU, one supplier, or one promotion (one-time issue), or if it's spread out (pointing to a DOS policy problem or a FEFO compliance issue in the warehouse).

## Summary

Inventory management decides how much buffer stock to hold and where, turning forecast uncertainty and supply variability into real numbers: safety stock, service level, and SKU classification. In a cold-chain/fast-food distribution network, it's a constant balancing act between avoiding stockouts on brand-critical items and avoiding waste on perishable product. Every replenishment and procurement decision downstream depends on getting this right. A Solution Analyst's job here mixes three things: keeping the data trustworthy, making sure the policy math is sound, and helping planners, buyers, and finance agree on how to handle exceptions.

## Related Topics

- [Demand Planning](02-Demand-Planning.md)
- [Forecasting](03-Forecasting.md)
- [Supply Planning](04-Supply-Planning.md)
- [Replenishment](06-Replenishment.md)
- [Procurement](07-Procurement.md)
- [Cold Chain Logistics](12-Cold-Chain-Logistics.md)
- [Supply Chain KPIs](18-Supply-Chain-KPIs.md)
