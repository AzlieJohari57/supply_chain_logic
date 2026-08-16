
# Table of Contents

1. What is supply chain
2. Where a Solution Analyst fits
3. SCOR framework
4. Service level vs. cost tradeoff
5. ABC / item segmentation
6. Important KPIs (6.1 Cold chain, 6.2 MAPE vs WMAPE)
7. Top 3 KPI per SCOR stage
8. Lot / batch traceability
9. SAP, Data Platforms and Data Warehouse (9.1–9.4)
10. Order-to-cash / procure-to-pay flow (10.1–10.3)
11. Practical Data use case (11.1–11.2)
12. Common issues per SCOR stage (12.1–12.5)
13. Common terminology

*Flow: definition → role → the big framework → core tradeoffs/principles → how it's measured (KPIs, then per-stage KPIs) → a key data concept → the systems that run it → the detailed transaction flows within those systems → hands-on analyst technique → applying it per SCOR stage → glossary.*

# 1. what is supply chain 
  

- Moving a product from raw material → factory → warehouse → truck → the customer's door, plus the planning that decides how much moves and when.

- Get the right product, in the right amount, to the right place, at the right time, at the right cost, without the customer ever seeing how hard that is.

# 2. Where a Solution Analyst fits

- Every link in that chain runs on a system (SAP, WMS, TMS, forecasting tools) and every system runs on data. 
- A Solution Analyst is the bridge: you translate a messy business problem ("we're stocking out of buns in the north region") into a data/system solution (a report, a rule change, a new forecast logic, an integration fix).

# 3 SCOR - Plan / Source / Make / Deliver / Return 

SCOR: 
- S - Supply
- C - Chain
- O - Operations
- R - Reference

1. PLAN    →  decide what should happen (forecast, how much to buy/make/ship)
2. SOURCE  →  buy it (suppliers, purchase orders, receiving)
3. MAKE    →  produce it (portion patties, assemble, kit)
4. DELIVER →  store & move it (warehouse, transport, to the restaurant)
5. RETURN  →  send stuff back (spoiled, wrong, recalled)

### at HAVI 

1. PLAN     forecast McD demand, decide DC stock levels
2. SOURCE   buy beef, buns, packaging from suppliers
3. MAKE     build kits, repack promo bundles (very light — HAVI does NOT process/portion food; beef patties arrive already made, frozen, and cased from meat processors like Lopez Foods)
4. DELIVER  the big one — warehouse + trucks to restaurants
5. RETURN   recalls, expired product, damaged goods back


## 3.1 Why it matters 

It tells you if it's a *planning* or an *execution* problem. Completely different fix.


**"Restaurant ran out of buns"**

- Plan bucket?     forecast was too low → fix the forecast
- Source bucket?   supplier didn't deliver → chase supplier
- Deliver bucket?  buns sat in the DC, truck missed it → fix the route

Same symptom. Three different root causes, three different teams.

## 3.2 The two families

    - PLAN                = the brain  (deciding)
    - SOURCE/MAKE/DELIVER = the hands  (doing)

- Planning problem → the decision was wrong (bad forecast, wrong stock target)
- Execution problem → the decision was fine, the doing failed (truck late, short pick)

    - SOURCE   =  Procure-to-Pay (buying)
    - DELIVER  =  Order-to-Cash (selling/shipping)
    - PLAN     =  the forecast that starts it all

# 4. Service level vs. cost tradeoff

**What is "service level"?**
How reliably you deliver what was ordered — measured by things like OTIF and fill rate. Higher service level = customers get the right stuff, on time, more often.

**What is "cost" here?**
What it takes to hit that service level. Mainly: safety stock (extra inventory held just in case), which sits in the warehouse, ties up cash, and eventually risks expiring unused.

**Why they trade off:**
You can't minimize both sides at once — less stock cuts waste but risks stockouts, more stock cuts stockouts but risks waste. The target service level is a deliberate choice of how much stock-cost/waste to accept in exchange for fewer stockouts, not an accident.

| Too little stock | Too much stock |
|---|---|
| Stockouts → miss OTIF/fill rate → fail the customer | Sits around → ties up cash → expires → waste |

- Pushing fill rate/OTIF up always costs more — more safety stock, more waste risk, more express freight
- There's no "just make it 100%" — every service level target is a deliberate cost/service balance someone chose
- Why an analyst needs this: a KPI miss isn't automatically a failure — it might be the tradeoff working as designed, not a broken process

**Example:**

| Target fill rate | Safety stock needed | Waste risk |
|---|---|---|
| 95% | Lower | Lower |
| 99.9% | Much higher | Much higher — excess stock expires |

Chasing the last 4.9% costs far more than the first 95%. That gap is the tradeoff.

# 5. ABC / item segmentation

- Not all SKUs matter equally — a handful of high-volume items (e.g. beef patties, buns) drive most of the volume; the rest is long tail
- A = top movers, tightest control. B = mid movers. C = slow movers, loosest control
- Why an analyst needs this: an aggregate KPI can look fine while a top-mover ("A" item) is quietly stocking out — segment by item importance, not just by zone/region

**Example:**

| Item | Class | Daily volume | If it stocks out |
|---|---|---|---|
| Beef Patty | A | 5,000 cases | Menu-wide impact, urgent |
| Napkins | C | 50 cases | Minor, can wait |

Same "1 stockout" — very different urgency depending on class.

# 6. Important KPI's 

The most important KPIs to know, ordered by how often you'll use them at HAVI.

| KPI | What it measures | In plain words |
|---|---|---|
| **OTIF (On-Time-In-Full)** | % of orders delivered complete and on schedule | Did it arrive on time AND all of it? One late or one missing → fail. The big scorecard number. |
| **Case Fill Rate** | % of ordered cases actually shipped | Of what they asked for, how much did we send? Gives partial credit, unlike OTIF. |
| **Waste %** | % of product thrown away | Spoiled, expired, damaged. Huge for HAVI — frozen/fresh food dies fast. |
| **Cost-to-Serve** | Total supply chain cost per case | What it costs us to move one case. HAVI's profit lever — cut this, keep more. |
| **Inventory Turns / Days of Supply** | How fast stock moves | How long the stock lasts. Too much = cash frozen + spoilage. Too little = stockouts. |
| **Forecast Accuracy (MAPE/WMAPE)** | How close the forecast was to real demand | Did we guess demand right? A wrong guess breaks everything downstream. |
| **Perfect Order Rate** | % of orders with zero errors | OTIF plus right paperwork and no damage. The strictest test. |
| **Cash-to-Cash Cycle Time** | Days between paying suppliers and getting paid | How long our money is tied up. More finance than daily analyst work. |

**Most important two for you:** OTIF (how HAVI is judged) and Cost-to-Serve (how HAVI profits).

**The trap on every KPI — it's a definition dispute, not a math dispute:**

- "Is a partial delivery a fail?" → OTIF says yes, Fill Rate says partial
- "On time = by due date, or by end of that day?" → moves the number a lot
- "Waste — over cases handled, or cases sold?" → different denominators, different %

Before building any KPI report, pin down:
1. What counts in the top (numerator)?
2. What counts in the bottom (denominator)?
3. What's excluded?

## 6.1 Cold chain

Temperature zones (frozen/chill/ambient), shelf life, FEFO (first-expired-first-out) not FIFO, temperature excursions. This is HAVI's defining constraint — a data model that ignores shelf life is useless to them.

## 6.2 MAPE vs WMAPE (forecast accuracy)

### Definition

| Metric | Definition |
|---|---|
| **MAPE** (Mean Absolute Percentage Error) | Average the % error across items — every item counted equally, regardless of size |
| **WMAPE** (Weighted MAPE) | Average the % error weighted by volume — big items dominate, tiny items barely move it |

### Example data

One dataset, used for every example below:

| Item | Ordered (Actual) | Forecasted | Miss = \|Actual−Forecast\| | % Miss = Miss÷Actual |
|---|---|---|---|---|
| Beef Patties | 5000 | 4900 | 100 | 2% |
| Napkins | 20 | 60 | 40 | 200% |

### Example calc — step by step

**MAPE** = average of the % Miss column (every item weighted the same)
1. % Miss: Patties = 2%, Napkins = 200%
2. Add them: 2% + 200% = 202%
3. Divide by number of items: 202% ÷ 2 = **MAPE = ~101%**

**WMAPE** = total Miss ÷ total Actual (pooled, so big items dominate)
1. Sum of Miss: 100 + 40 = 140
2. Sum of Actual: 5000 + 20 = 5020
3. Divide: 140 ÷ 5020 = **WMAPE = ~2.8%**

Same data, two very different answers (101% vs 2.8%) — because MAPE let Napkins' tiny volume swing the number just as hard as Patties' huge volume.

### Use case

| Metric | Use case |
|---|---|
| **WMAPE** | Measuring real business/cost impact, reporting to leadership, scorecards |
| **MAPE** | Checking if the model is reliable across every item, not just the big ones |
| **% Miss per item** (no averaging) | Finding exactly which item the model is bad at |

### MAPE = model issue, WMAPE = business issue

- **MAPE answers:** is there a model issue? (is the forecasting process broken on some item, regardless of size)
- **WMAPE answers:** is there a business issue? (are forecast errors actually costing us money/service)

| If... | Then... |
|---|---|
| **WMAPE is high** | There's already a real business problem — it's bad enough on big-volume items to show up in cost/service. No need for MAPE to tell you this. |
| **MAPE is high (even if WMAPE is low)** | There's a model issue somewhere — the process is producing a bad forecast on at least one item. Doesn't cost money yet, but needs investigating before it does (small item grows, or the same broken logic hits a big item later). |

Using the same data: WMAPE = ~2.8% (low, no business problem yet) but MAPE = ~101% (high) → model is broken on Napkins specifically, investigate now before it becomes a WMAPE/business problem.

### Best KPI balance — MAPE/WMAPE by ABC class

Don't use one flat target for everything — set the accuracy bar per class, tightest on A, loosest on C:

| Class | Target WMAPE | Why |
|---|---|---|
| A | 5–15% | High volume, most predictable, costs the most when wrong — held tightest |
| B | 15–25% | Moderate volume and predictability |
| C | 25–40%+ | Low volume, naturally noisy, cheap when wrong — not worth chasing tighter |

MAPE has no target — it's not a KPI you aim for, it's a diagnostic to catch which item broke the model, checked per class/item as needed.

# 7 Top 3 KPI per SCOR stage

| Stage | Top 3 KPI |
|---|---|
| **PLAN** | Forecast Accuracy (MAPE/WMAPE) · Inventory Turns / Days of Supply · Safety Stock Accuracy (planned vs. actual buffer needed) |
| **SOURCE** | Supplier OTIF · PO Cycle Time (PO raised → goods received) · Purchase Price Variance (actual price paid vs. agreed/standard price) |
| **MAKE** | Kit BOM Accuracy (actual kit contents vs. declared components — not food yield, HAVI doesn't process food) · Capacity Utilization (% of line/labor capacity used) · First Pass Yield / Repack Accuracy (right first time, no rework) |
| **DELIVER** | OTIF (On-Time-In-Full) · Case Fill Rate · Cost-to-Serve |
| **RETURN** | Waste % · Recall Traceability Time (how fast a lot can be traced end to end) · Return/Complaint Rate (% of orders resulting in a return) |

# 8. Lot / batch traceability

- Every batch of product carries a lot/batch number from the point it's made or packed
- When a recall happens, you trace exactly which batch went to which restaurant, on which date
- Why an analyst needs this: this is a different data concept from item-level tracking — RETURN/recall questions need lot-level data, not just item-level

**Example:**

| Item | Lot number | Shipped to | Ship date |
|---|---|---|---|
| Beef Patty | LOT-2026-0512 | Restaurant #204 | 12 May |
| Beef Patty | LOT-2026-0519 | Restaurant #204 | 19 May |

If LOT-2026-0512 is recalled, only the 12 May delivery is affected — not everything ever sent to #204.

# 9. SAP, Data Platforms and Data Warehouse Application 

- SAP + Execution systems → run the business today
- Data Warehouse → analyse the business

So in practice:

- Operations people live in SAP + Execution Systems all day
- Analysts (you) live in the Data warehouse and Power BI
- SAP directly only when investigating something weird

## 9.1 Master Data

- A dictionary / list of facts — reference data, not transactional data
- The whole end-to-end supply chain process relies on it
- SAP is the system of record — WMS/TMS/DW all hold copies replicated from it. Copies can drift; SAP is the source of truth

1. What is this item? — e.g. a case should hold 40 patties, but the system says 36 → master data error
2. Where does it live? — the location record (a plant, a warehouse, a specific storage bin)
3. Who buys it and who sells it? — customer records and vendor/supplier records
4. What's it made of? — the bill of materials (BOM), i.e. the recipe or parts list
5. What does it cost? — the pricing records

## 9.2 SAP S/4HANA (ERP Platform)

- The application layer — what users click (orders, invoices, sales)
- Transactional data sits on top of master data, which is the foundation

- MM (Materials) — tables: MARA, MARD, MSEG, EKKO
- SD (Sales) — tables: VBAK, VBAP, LIKP, VBRK
- FI (Finance) — tables: BKPF, BSEG

- **Doesn't have its own database** — everything updates in the SAP HANA DB

## 9.3 Execution Systems

- The physical layer — what happens on the floor, not in the office
- Own databases (unlike MM/SD/FI, which share SAP HANA)
- e.g. WMS, TMS, MES
- Uses master data (copy replicated from SAP) as reference
- Sends only summaries up to SAP HANA
- Sync is a scheduled batch interface job, not real-time — if it fails or lags, that's why two systems disagree, not because either one is "wrong"

## 9.4 Data Warehouse

- Combination of master data, SAP HANA, and execution systems → complete view of the data

# 10. Order-to-cash / procure-to-pay flow

- **PROCURE-TO-PAY** =>  you buy from suppliers : money OUT
- **ORDER-TO-CASH**  =>  you sell to customers  : money IN


## 10.1 Importance of Order-to-cash / procure-to-pay flow

### 1. Why it matters for business  
    
1. **It is how money moves.** 
    - No steps, no cash. A stuck order means money you earned but haven't been paid.
2.  **It stops you paying for stuff you never got.**
    - You only pay after someone confirms the truck arrived and the goods were counted. Without that check, you'd pay for deliveries that never happened.
3. **It's your proof.**
    - When someone asks "why did we pay RM 2 million?" — the trail of records is the answer. No trail, no defence.

### 2. Why it matters for Analyst

1. **It tells you where things break.**
    - Every "where did my order go?" question is answered by walking the steps until you find the one that's missing.

2. **It tells you where the data is.**
    - Each step saves a record somewhere. Know the step, know which table to open.
 
3. **It's where your reports come from.**
    - Was it on time? Was it complete? How long to get paid? All of it comes from the timestamps on these records.


## 10.2 Procure-to-Pay example

Every item has a reorder point in master data:
   "when stock drops below 100 cases, reorder"

(the 100 = safety stock — sized off demand variability + lead time, not a random number)

Stock hits 95  →  SAP flags it  →  planner sees it

Planner reviews the flag  →  approves  →  SAP creates Purchase Order  →  sent to supplier

## 10.3 Order-to-Cash example

Restaurant places an order in SAP → order confirmed against stock

Warehouse (WMS) picks and packs it → truck (TMS) delivers to the restaurant

Restaurant signs proof of delivery → SAP creates the invoice → McDonald's pays

# 11. Practical Data use case 

## 11.1 Usecase of master data 

### 11.1.1 Validation
- Check if a transaction conforms to a reference value

### 11.1.2 Enrichment
- Turn a meaningless code into something a human/business user can read, e.g. supplier_code → supplier_name

### 11.1.3 Segmentation
- "Which group is the problem?"
- Group by a master data label to split one number into smaller numbers and find where the issue actually is.

**Example:**

| item | zone (master data) | ordered | confirmed |
|---|---|---|---|
| Beef Patty | FROZEN | 100 | 99 |
| Lettuce | CHILL | 50 | 42 |
| Ketchup | AMBIENT | 30 | 30 |

Overall fill rate = 95% (looks fine).

Split by zone:

| zone | fill rate |
|---|---|
| FROZEN | 99% |
| AMBIENT | 100% |
| CHILL | 84% |

→ The problem is CHILL, not everything. The master data label (zone) is what let you find that.

### 11.1.4 Business-rule input

- Use the number to calculate something
- Take a master data value and do math with it to create a brand-new value, then judge the row against it.

**Example:**

| order_date | lead_time_days (master data) | expected arrival | actual arrival | status |
|---|---|---|---|---|
| May 1 | 1 | May 2 | May 2 | on time |
| May 1 | 2 | May 3 | May 4 | late |

`expected arrival = order_date + lead_time_days`. That value didn't exist anywhere until you computed it from master data. Then you compare it to the actual arrival.


## 11.2 Data Root Cause Analysis

### Rule 0: Is this a data problem, or a real problem?
Before you open SQL — a genuinely bad night in the warehouse looks identical
to a broken query. Ask ops "did something actually happen last night" first.
Don't debug a pipeline that isn't broken.


### Where do I look?

| Something looks wrong about... | Go here |
|---|---|
| What was ordered / billed / in stock? | **SAP** |
| Who, where, when, why it failed? | **WMS / TMS** |
| Was it forecast right? | **Planning** (`dp_forecast`) |
| Did the supplier deliver? | **SOURCE** (PO / goods receipt) |
| What got wasted / written off? | **RETURN** (waste) |
| Two systems disagree? | compare **master data**, check last sync |
| Data missing / looks incomplete? | check **batch load time** — may not have arrived yet |
| Trend, or needs 2+ systems? | **Data warehouse** |

### 2. Walk the chain, stop at the first failure
Order exists? ──► Picked in full? ──► Left on time? ──► Slow transit? ──► Wasted after delivery?
SAP              WMS                TMS               TMS                RETURN


Don't blame transit if the order was already wrong.

### 3. The usual gotchas
| Check | What it means |
|---|---|
| Master data right? | wrong units per case, missing shelf life — silent, no error |
| Sync ran? | a stale **copy**, not wrong on purpose |
| As of when? | master data has history — "current" vs "at transaction time" can disagree |
| Data loaded yet? | nightly batch, not real-time — missing ≠ wrong |
| Grain mismatch? | joining coarse to fine multiplies totals |
| Same definition? | "on time" means different things to different teams — get this signed off *before* you build, not after someone disputes your number |

### 4. Who actually fixes it (don't fix it yourself, route it)
| Root cause | Owner |
|---|---|
| Wrong/drifted master data | MDM / SAP team |
| Short picks, DC delays | Warehouse ops |
| Late departure, slow transit | Transport / carrier |
| Bad forecast | Demand planning |
| Batch lag, missing data | Data engineering / IT |
| Definition dispute | Whoever owns the KPI — needs sign-off, not a fix |

### 5. Before you publish a number
- Compare to last week / same period — does the swing make sense?
- Check your date range boundaries — off-by-one is the #1 silent bug
- Spot-check 2-3 individual rows by hand before trusting an aggregate

### 6. How you hand it off

- Not: "found a bug in the join." 
Say: **what's wrong → why (root cause) → who it affects → what needs to happen → by when.**

- One sentence a non-technical stakeholder can act on, not a SQL diff.


# 12 Common issues per SCOR stage

Top 3 issues per SCOR stage — real cause, example, fix.

## 12.1 PLAN

| # | Issue | Example | What a Solution Analyst builds |
|---|---|---|---|
| 1 | Forecast miss (high MAPE/WMAPE) | Promo not flagged → demand spike missed → stockout | A forecast-accuracy report (MAPE/WMAPE by SKU/region, trended weekly) + a join between the promo calendar table and the forecast table so un-flagged promo SKUs surface as an exception before the week runs, not after |
| 2 | Stale safety stock | Lead time variability changed, safety stock formula never updated → chronic stockout or excess | A query that recomputes safety stock from actual lead-time variance + demand std dev and diffs it against the master data value — output a "stale safety stock" list (>X% delta) routed to planning, not a manual recalculation |
| 3 | Sales/ops not aligned (no S&OP) | Sales commits volume ops can't supply → short shipment | A single reconciliation report showing sales commit qty vs. supply plan qty side by side per SKU/week, so the gap is visible with numbers before the S&OP meeting instead of being argued in the room |

**Terms:** MAPE/WMAPE = forecast error %, how far off the guess was (WMAPE weights big-volume items more so one small SKU doesn't skew the number) · Safety stock = extra buffer inventory kept in case demand or delivery isn't exactly as planned · S&OP = Sales & Operations Planning, a recurring meeting where sales and supply agree on one shared number instead of each team using its own

## 12.2 SOURCE

| # | Issue | Example | What a Solution Analyst builds |
|---|---|---|---|
| 1 | Supplier late/short delivery | Bun supplier misses PO date → DC can't fulfil orders | A supplier OTIF scorecard computed from PO promised-date vs. GR actual-date, refreshed automatically, with an alert when a PO passes its promised date with no GR posted |
| 2 | Receiving mismatch | GR quantity ≠ PO quantity, no one catches it | An automated 3-way match exception report (PO qty vs. GR qty vs. invoice qty) that only surfaces rows outside tolerance, so procurement/AP review exceptions instead of every line |
| 3 | Bad vendor/pricing master data | Wrong unit price on record → wrong invoice, payment dispute | A recurring audit query comparing current vendor/price master data against last-paid invoice price, flagging drift for MDM to correct at the source instead of patching each transaction |

**Terms:** PO = Purchase Order, the document that says what you ordered · GR = Goods Receipt, the record made when goods physically arrive and get counted · 3-way match = only pay an invoice if PO, GR, and Invoice all agree — catches paying for stuff that never arrived · MDM = Master Data Management, keeping reference data (vendors, items, prices) clean and consistent

## 12.3 MAKE

**Note on HAVI:** HAVI does not process/portion food — beef patties arrive already made, frozen, and cased from meat processors (e.g. Lopez Foods). HAVI's MAKE is limited to kitting/repacking (e.g. Happy Meal box + toy + insert, promo bundles). Issue #1 below (BOM/recipe) is the general SCOR concept — for HAVI it applies to **kit BOMs** (what should be inside a kit), not food recipes.

| # | Issue | Example | What a Solution Analyst builds |
|---|---|---|---|
| 1 | Wrong kit/pack BOM | System says a promo kit = box + toy + insert, actual pack is missing the insert | A comparison report joining kit BOM master data (declared components) against actual pack/scan transactions, flagging kits where the components don't match, routed to MDM for correction |
| 2 | Kitting/repack error | Wrong case count built during repack | A scan-vs-expected reconciliation report at the pack step (expected count from the order vs. scanned count), flagged same-shift so it's caught before the truck leaves |
| 3 | Peak capacity shortfall | Volume spikes, labor/line capacity can't keep up | A capacity-vs.-forecast report per line/shift, run ahead of the peak window, so planners see the gap in numbers days before it becomes a miss |

**Terms:** BOM = Bill of Materials, the parts list for an item (e.g. what should be inside a promo kit) · Kitting = repacking or bundling separate items into a new combined pack

## 12.4 DELIVER

| # | Issue | Example | What a Solution Analyst builds |
|---|---|---|---|
| 1 | Short pick at DC | WMS pick doesn't match order qty → fails fill rate | A pick-accuracy report (WMS confirmed qty vs. ordered qty) segmented by bin/zone/item — pinpoints *where* shortages cluster, so cycle counts get prioritized on those bins instead of counting the whole warehouse blind |
| 2 | Late departure / slow transit | Truck leaves late or hits delay → misses OTIF | A carrier/lane on-time dashboard built from TMS departure/arrival timestamps vs. planned, flagging carriers or lanes consistently below threshold for the transport team to act on |
| 3 | Temperature excursion | Chill product rises above threshold in transit → quality risk | An exception report from cold-chain sensor data flagging excursion events by shipment, joined to the lot/item affected — feeds directly into waste and quality investigation instead of relying on a driver reporting it |

**Terms:** WMS = Warehouse Management System, software that runs the warehouse floor (picking, storing) · Pick accuracy = % of orders pulled correctly off the shelf · Slotting = deciding where each item sits in the warehouse for faster/safer picking · TMS = Transport Management System, software that plans/tracks trucks and routes · Temperature excursion = product goes outside its required temperature range · FEFO = First-Expired-First-Out, ship the item closest to expiry first (not just the oldest one in — that's FIFO)

## 12.5 RETURN

| # | Issue | Example | What a Solution Analyst builds |
|---|---|---|---|
| 1 | Weak lot traceability | Can't isolate which shipments a recalled lot touched → recall over-scopes | A lot-to-shipment traceability query — given one lot number, returns every restaurant + ship date it went to in seconds. Built and tested *before* a recall happens, not during one |
| 2 | High spoilage/waste | Stock expires before use, especially cold chain | A waste % report by item/zone/DC, paired with a FEFO-compliance metric (how often the oldest-expiry stock actually shipped first) — pinpoints *where* FEFO isn't being followed, not just that waste is high |
| 3 | Vague return reason codes | Returns logged as "other" → root cause never found | Can't fix ops behavior directly — instead build a data quality check that flags when "other"-coded returns exceed X% of total, and route it back to the process owner with the number as evidence a reason-code list needs fixing |

**Terms:** Lot / batch = a numbered group of product made or packed together, used to trace exactly which shipments a bad batch reached · Root-cause tagging = labeling *why* a return happened (damaged, expired, wrong item) instead of just "returned," so patterns can be found later

# 13 Common terminology

- **SCOR model** — the Plan/Source/Make/Deliver/Return framework.
- **Node** — any physical point in the network (plant, DC, restaurant).
- **Lead time** — time between placing an order and getting the goods.
- **Cost-to-serve** — the full cost of getting product to a customer.
- **Bullwhip effect** — small demand changes get bigger as they move upstream through the chain.
- **Network design** — the layout of plants/DCs/routes serving customers.
- **Landed cost** — total cost of a product once it arrives (product + freight + duties + handling).
- **Push vs. pull** — whether product ships based on a forecast (push) or on actual demand (pull).
- **P2P (Procure-to-Pay)** — Requisition → PO → Goods Receipt → Invoice → Payment (buying side, money OUT).
- **O2C (Order-to-Cash)** — Sales Order → Fulfillment/Shipping → Invoice → Payment collection (selling side, money IN).
- **MRP (Material Requirements Planning)** — calculates what to produce/order, how much, and when — based on demand, BOM, lead times, and current inventory.
