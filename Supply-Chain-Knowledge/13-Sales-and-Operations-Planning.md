# Sales and Operations Planning (S&OP)

## Overview

Sales and Operations Planning (S&OP) is a monthly cycle. It matches what the sales side wants to sell with what supply chain can actually make, move, and deliver. Remember this: **S&OP is not a meeting, a spreadsheet, or a forecast — it's a set of decisions made on a regular schedule.** A good S&OP process ends with one agreed plan. Sales, Marketing, Finance, and Supply Chain all commit to it for the next 3-18 months. The plan is refreshed every month.

Picture a company like HAVI that runs supply chain for a fast food chain like McDonald's. S&OP is what turns "Marketing wants a new chicken sandwich nationwide in June" into real numbers. Those numbers tell a co-packer (an outside factory that makes products for the brand), a distribution center, and a trucking network exactly what to do. This happens early enough that nobody is scrambling in week 3 of the promotion, wondering where the special bun went.

## Why this matters

Without S&OP, demand and supply slowly drift apart. Eventually they collide, and the collision is expensive: stockouts at restaurants during a promotion, piles of old inventory after a bad forecast, rush-shipping costs that eat up profit, or a co-packer running overtime because nobody warned them volume was tripling. S&OP catches these problems early — ideally 2-4 months ahead. That gives time to fix things cheaply (change a purchase order, move up a raw material buy) instead of expensively (air freight, rationing to restaurants, lost sales).

For a company like HAVI that manages supply chain for a client brand, S&OP also builds trust. The brand needs to believe that when they announce a big promotion, the supply chain will be ready. Sticking to the S&OP process is what earns that trust.

## Business problem being solved

S&OP solves one core problem: **the demand side and supply side of a business work with different information, different schedules, and different goals. Left alone, they won't naturally line up.**

- Marketing and Sales want more revenue and more customers. They think in campaigns, limited-time offers (LTOs), and new menu items.
- Supply Planning and Manufacturing care about cost, keeping factories busy, and hitting service targets. They think in lead times, minimum order sizes, and co-packer contracts.
- Finance cares about profit margin and cash. They think in budgets and the cost of holding inventory.

Left on their own, each group builds its own version of "the plan," and those plans won't match — sometimes by 5%, sometimes by 40%. S&OP forces everyone to agree on **one number** before it turns into a problem on the loading dock.

## Business objectives

- Build one agreed demand and supply plan (usually looking 3-18 months ahead) that the whole business follows.
- Catch demand/supply mismatches early, so they can be fixed cheaply (a changed order, a rescheduled shift) instead of expensively (rush shipping, rationing, panic buying).
- Give leaders a clear way to make trade-off calls — for example: "We can fully support Plan A, only 80% of Plan B, or spend $X on more co-packer capacity to support both."
- Keep a running record of forecast accuracy and plan-versus-actual results, so the company gets better at planning over time.
- Connect the long-range plans (IBP, annual budget) down to daily work (weekly restocking, daily warehouse tasks).

## Where this fits in the end-to-end supply chain

S&OP sits in the **middle layer** of planning — below big-picture planning (IBP, annual budget, 3-year strategy) and above daily execution (weekly forecasting, daily restocking, warehouse scheduling, trucking).

```mermaid
flowchart TD
    A[Strategic Planning / Annual Budget<br/>Horizon: 1-3+ years] --> B[Integrated Business Planning<br/>Horizon: 12-24 months]
    B --> C[Sales & Operations Planning<br/>Horizon: 3-18 months, monthly cycle]
    C --> D[Demand Planning & Forecasting<br/>Horizon: weekly/monthly detail]
    C --> E[Supply Planning<br/>Horizon: weekly/monthly detail]
    D --> F[Replenishment & Inventory Management<br/>Horizon: daily/weekly]
    E --> G[Manufacturing / Procurement Execution<br/>Horizon: daily/weekly]
    F --> H[Warehouse Operations & Transportation<br/>Horizon: daily]
    G --> H
    H --> I[Restaurant / Customer Delivery]
```

Demand Planning answers "what will we sell?" Supply Planning answers "how do we make and move it?" S&OP is where both answers meet, get debated, and get turned into one plan that Finance also signs off on.

## Stakeholders involved

- **Demand Planning / Commercial Planning** — builds the statistical forecast and the agreed demand number.
- **Sales / Account Management** (the team that works directly with the client, like HAVI's team covering McDonald's) — brings news about promotions, menu changes, and new store openings.
- **Marketing** — owns the campaign calendar and the volume expected from each promotion.
- **Supply Planning** — turns demand into a workable supply plan: production schedules, co-packer assignments, raw material and packaging needs.
- **Manufacturing / Co-Packer Operations** — confirms real capacity and how much flexibility they have.
- **Procurement** — flags shortages in raw materials or packaging (like a sauce that only one supplier makes).
- **Logistics / Distribution** — confirms warehouses and trucks can handle the plan, including cold storage needs.
- **Finance** — turns the volume plan into revenue, cost, and profit numbers.
- **Executive Leadership (GM, VP Supply Chain, CFO)** — makes the final calls when teams can't agree on their own.
- **Client/Customer stakeholders** (for a 3PL, a company that runs supply chain for another brand) — the brand's own teams, who need their promotion plans to match what the network can deliver.

## Inputs

- Statistical baseline forecast (from Demand Planning tools)
- Sales and marketing info: promo calendar, new product launches, new or closed restaurants
- Past actuals: shipments, sales, point-of-sale data from restaurants
- Current inventory levels across the network (warehouses, co-packers, in transit)
- Supply limits: factory capacity, co-packer contract minimums, ingredient and packaging lead times
- Financial targets: budget, revenue goals, margin goals
- Unresolved issues from last month's cycle
- Outside risks: hurricane season, commodity price swings, supplier problems

## Outputs

- One agreed demand plan and supply plan, broken down by product, month, and region
- A list of gaps and how each will be fixed (build inventory early, rush capacity, scale back the promotion, or accept some risk)
- A leadership summary showing the plan, key risks, and decisions made
- Updated limits for next cycle (for example: "co-packer confirmed they can handle 130% capacity with 8 weeks' notice")
- A finance check showing how the plan affects revenue, cost, and profit versus budget
- Action items with owners and deadlines

## Common terminology

- **Demand Review** — the step where Demand Planning and Sales/Marketing agree on one demand forecast.
- **Supply Review** — the step where Supply Planning checks if the network can deliver that demand and flags any gaps.
- **Pre-SOP (Reconciliation Meeting)** — the working-level meeting where gaps between demand and supply get debated. Only real problems get sent up to leadership.
- **Executive S&OP (E-S&OP)** — the monthly leadership meeting where final decisions get made and the plan is approved.
- **Consensus Forecast** — the one agreed demand number, replacing separate competing forecasts.
- **Gap Analysis** — the measured difference between what's wanted and what supply can deliver.
- **Rough-Cut Capacity Planning (RCCP)** — a quick check of whether factories, co-packers, and workers can handle a proposed plan, without detailed scheduling.
- **Demand Shaping** — changing demand on purpose (through promo timing or pricing) to better match what's available.
- **Rolling Horizon** — always planning the same number of months ahead, dropping the oldest month and adding a new one each cycle.
- **One Number Planning** — the rule that there is only one agreed plan number, not a separate Sales number and Ops number.
- **Playbook / Scenario Planning** — backup plans made ahead of time (like "if the LTO sells 20% more than expected, here's what we do").

## Important KPIs

- **Forecast Accuracy / MAPE (Mean Absolute Percentage Error)** — how close the agreed forecast was to what actually happened, tracked by product, category, and region.
- **Forecast Bias** — whether the forecast is consistently too high or too low (a steady 8% over-forecast on one item is a bias problem, not random error).
- **On-Time In-Full (OTIF)** — how well actual deliveries matched the promised service level.
- **Plan Attainment / Plan-vs-Actual Volume** — how close real shipments or production came to the agreed plan.
- **S&OP Cycle Adherence** — whether the monthly cycle ran on time with the right people and data (a health check on the process itself).
- **Inventory Days of Supply** — tracked against plan to catch building problems early.
- **Gap Closure Rate** — percentage of flagged demand/supply gaps that got fixed before they caused real problems.
- **Forecast Value Add (FVA)** — checks whether human changes to the forecast actually made it better or worse.

## Common business decisions

- Should we accept a promotion's forecasted volume as-is, or ask Marketing to roll it out region by region instead?
- Do we build inventory ahead of a known demand spike, or is that too risky for a short-shelf-life cold-chain item?
- If a co-packer can only stretch to 110% capacity but demand needs 130%, do we ration supply across restaurants, find a backup co-packer, or ask Marketing to shrink the promotion's reach?
- Is a repeated forecast bias reason enough to change the forecasting model or how overrides are handled?
- When 30 new restaurants are announced for next quarter, can the current warehouse network handle it, or do we need a bigger network review?
- Should slow-selling products found in the demand review be dropped, and what's the plan to sell off remaining stock?
- If Finance's revenue plan and Supply Chain's volume plan don't match, whose number changes — and does that need a leadership decision?

## Real-world examples

**Example 1 — LTO capacity crunch.** In the monthly demand review, Marketing announces a nationwide launch of a new sandwich with a special bun, planned for next month. The forecast says this needs 30% more bun volume than the bakery co-packer currently makes. In the supply review, Supply Planning finds the bakery can only stretch to 15% above normal in the time available — going higher needs a second shift, which needs 6 weeks' notice they don't have. This gap goes to Pre-SOP as a formal issue. Three options come out of that meeting: (1) launch region by region over 2 weeks instead of all at once, (2) rush a second bakery through approval, or (3) accept some risk of running out in week one. Executive S&OP picks option 1, a phased regional launch, because it protects the promise that "no restaurant runs out," without the risk of rushing a new supplier through quality checks.

**Example 2 — chronic over-forecast bias.** For four months in a row, a salad line has been over-forecast by about 12%, leading to markdowns and waste (a real cost given its short shelf life). The demand review flags this as a bias problem, not bad luck. The cause: a Sales team member keeps adding an optimistic "this will be the summer salads finally take off" adjustment. The fix: Demand Planning shows data proving the override hurts accuracy, and the group agrees to cap manual overrides at +/-5% unless there's a documented reason.

**Example 3 — new restaurant openings outpacing warehouse capacity.** The client announces 40 new restaurants in one quarter, all in one region. The supply review finds the regional warehouse is already near full capacity, and the new stores would push it over the edge — during back-to-school season, already a busy time. This goes to Executive S&OP as a capacity decision. The result: an 8-week deal to share space with a nearby warehouse until things settle down.

## Enterprise systems involved

- **SAP IBP (Integrated Business Planning) for S&OP module** — widely used for matching demand and supply, running scenarios, and managing the reconciliation steps.
- **Kinaxis RapidResponse** — popular for fast what-if planning during Pre-SOP.
- **o9 Solutions** — increasingly common for combined demand-supply-financial planning with strong AI/ML forecasting.
- **Blue Yonder Luminate Planning** — used for demand and supply planning in retail and food supply chains.
- **Anaplan** — often used for the finance side and leadership scenario modeling, thanks to its flexibility.
- **OMP (Aurora)** — used in factory-heavy environments for detailed production planning feeding into S&OP.
- **SAP ECC / S4HANA** — the source of real transaction data (shipments, production, inventory) that feeds S&OP.
- **Power BI / Tableau** — used to build the leadership dashboards and slides showing plan-vs-actual, gaps, and KPIs.
- **Excel** — still widely used for building Pre-SOP scenario comparisons and leadership slides, even at companies with fancy planning tools.

## Data flow

```mermaid
sequenceDiagram
    participant DP as Demand Planning
    participant SL as Sales/Marketing
    participant SP as Supply Planning
    participant MF as Manufacturing/Co-Packers
    participant FN as Finance
    participant EX as Executive Leadership

    Note over DP,SL: Week 1: Demand Review
    SL->>DP: Promotional calendar, market intel, account updates
    DP->>DP: Generate statistical baseline forecast
    DP->>SL: Consensus demand forecast draft
    SL-->>DP: Adjustments/overrides with justification

    Note over SP,MF: Week 2: Supply Review
    DP->>SP: Finalized consensus demand plan
    SP->>MF: Capacity check request (RCCP)
    MF-->>SP: Confirmed/constrained capacity by period
    SP->>SP: Build supply plan, identify gaps

    Note over SP,FN: Week 3: Pre-SOP / Reconciliation
    SP->>FN: Gap analysis + scenario options
    FN->>FN: Financial impact modeling per scenario
    FN-->>SP: Recommended scenario(s)

    Note over EX: Week 4: Executive S&OP
    SP->>EX: Present reconciled plan + unresolved gaps
    FN->>EX: Financial view of each scenario
    EX-->>SP: Final decision on trade-offs
    EX-->>SL: Sign-off communicated to commercial teams
    SP->>SP: Publish final plan, feed next cycle
```

## Common challenges

- **"Shadow planning"** — Sales or Marketing keeps their own private forecast because they don't trust the agreed number, which breaks the "one number" rule.
- **Data latency** — restaurant sales data arrives late or doesn't match up, so the demand review starts with old data.
- **Fake capacity numbers** — co-packers or factories report ideal capacity instead of realistic flexible capacity, giving the supply review false confidence.
- **Escalation fatigue** — too many issues get pushed up to Executive S&OP because Pre-SOP isn't allowed (or doesn't have the right people) to solve them. This turns leadership meetings into working sessions instead of decision points.
- **Short shelf-life products** — fresh items like produce and dairy sauces can't just be built ahead to cover a shortage. This removes an option that works fine for shelf-stable goods.
- **Promotional volume uncertainty** — new promotions are harder to forecast than regular menu items because there's little history to compare against. The bigger the uncertainty, the harder it is for supply to commit.
- **Mismatched planning timelines** — Marketing may lock in a campaign 6 weeks out, but a bakery may need 10-12 weeks for special ingredients. No amount of process discipline fully fixes this gap, only manages it.
- **Competing needs across clients** — at a company managing multiple clients, one client's warehouse or co-packer request can conflict with another's, requiring clear rules on who gets priority.

## Best practices

- Keep a strict, published schedule (same week every month) so the company builds a routine instead of constant fire drills.
- Keep Pre-SOP genuinely able to solve 80%+ of gaps on its own — Executive S&OP should only handle real trade-off decisions, not routine disagreements.
- Track Forecast Value Add (FVA) to hold overrides accountable — an override should be proven to improve accuracy, not just reflect wishful thinking.
- Build a standing list of common risk scenarios (capacity crunch, weather, new store wave) so Pre-SOP isn't starting from scratch every time.
- Always bring at least two real options — not just a problem — to Executive S&OP. Leadership should choose between paths, not solve the problem live.
- Keep a running record of plan-vs-actual by product and region to catch bias early, before it turns into months of waste or stockouts.
- Treat the S&OP plan as final — if Supply Planning keeps getting overridden after the fact without going through proper channels, the whole process loses trust.

## How a Solution Analyst interacts with this topic

A Solution Analyst rarely runs S&OP, but plays a big part in making the process work in the systems:

- **Requirements gathering** for the S&OP planning tool (like SAP IBP or Kinaxis) — writing down exactly what level of detail (product, location, time) the demand and supply reviews need.
- **Data mapping and reconciliation** — figuring out why the demand plan in the planning tool doesn't match sales data or shipment history in the ERP system, often caused by a mismatch in units (cases vs. individual items).
- **Building and maintaining the Pre-SOP and Executive S&OP dashboards** — pulling plan-vs-actual, gap analysis, and scenario comparisons into Power BI or Excel in a format leaders can act on in 30 minutes.
- **Setting up master data** that supports the S&OP structure — product groupings, planning calendars, and warehouse groupings — so the reviews roll up correctly.
- **Testing** planning system updates or configuration changes (like a new promo planning feature) to confirm the numbers are right before launch.
- **Fixing data mismatches** between the planning tool and other systems (ERP, point-of-sale, warehouse system). A classic task is figuring out why Supply Planning's number doesn't match Finance's for the same month.
- **Writing specs** for improvements — like a new report showing gaps by co-packer, or a new data feed from a client.
- **Running the mechanics of the cycle** — scheduling, sending out materials ahead of time, recording action items and decisions, and tracking follow-through.

## Common interview/workplace questions

1. **"Walk me through a monthly S&OP cycle."** — Name the four stages (Demand Review, Supply Review, Pre-SOP/Reconciliation, Executive S&OP) and explain what each stage decides, not just what gets discussed.
2. **"What's the difference between S&OP and demand planning?"** — Demand planning makes a forecast. S&OP is the bigger cycle that checks that forecast against supply and finance, and ends in a decision.
3. **"How would you handle Sales and Supply Chain disagreeing on a number?"** — Talk about resolving it at Pre-SOP with data and options first. Only send real trade-offs up to Executive S&OP, and always bring options, not just the conflict.
4. **"How do you measure whether S&OP is working?"** — Point to forecast accuracy/bias trends, plan attainment, gap closure rate, and whether the cycle runs on schedule with the right people — not just "the meeting happened."
5. **"Tell me about a time you found a data mismatch between two systems."** — Use a real story: name the systems, explain the root cause (usually master data, units, or timing), and how you fixed and prevented it.
6. **"How does S&OP differ for a short shelf-life product vs. a shelf-stable one?"** — Short shelf life removes the "build ahead" option, making accurate forecasting and flexible capacity more important.
7. **"What would you do if a co-packer's stated capacity turned out to be wrong?"** — Talk about checking capacity data, running rough-cut capacity checks, and testing supplier numbers against past actual output.
8. **"How does S&OP differ for a company managing multiple clients versus a single manufacturer?"** — Multi-client companies must manage competing capacity needs and keep each client's data and priorities separate, adding complexity a single-company process doesn't have.

## Summary

S&OP is the monthly routine that keeps demand and supply from silently drifting apart. It runs on a repeatable cycle — Demand Review, Supply Review, Pre-SOP reconciliation, and Executive S&OP — and ends with one agreed plan that everyone follows, from Marketing to Manufacturing to Finance. Done well, it turns expensive last-minute crises (stockouts, rush shipping, wasted inventory) into cheap early fixes. For a Solution Analyst, S&OP is less about the meeting itself and more about making sure the systems, data, and reports behind it are trustworthy enough for the room to make good decisions fast.

## Related Topics

- [Demand Planning](02-Demand-Planning.md)
- [Forecasting](03-Forecasting.md)
- [Supply Planning](04-Supply-Planning.md)
- [Integrated Business Planning](14-Integrated-Business-Planning.md)
- [Supply Chain KPIs](18-Supply-Chain-KPIs.md)
- [Enterprise Systems](17-Enterprise-Systems.md)
