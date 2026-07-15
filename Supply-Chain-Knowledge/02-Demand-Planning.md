# Demand Planning

## Overview

Demand Planning decides "how much of this will we actually sell, and where." It's easy to mix up with Forecasting (the next document), but they're not the same thing. Forecasting is the math — it says "based on the last 104 weeks of sales, next week's demand for a case of frozen fries at this DC (distribution center) is 1,240 cases." Demand Planning is the *process* around that number: who checks it, who challenges it, who adds context the math can't see (a marketing promo, a competitor closing a store, a new restaurant opening nearby), and who signs off on the final number that Supply Planning will act on.

Think of it this way: Forecasting is the calculator. Demand Planning is the meeting where people argue about whether to trust the calculator, and adjust the number based on things only people know.

## Why this matters

If Demand Planning doesn't happen — if the statistical forecast just flows straight to Supply Planning with no human check — the business can't react to anything the math doesn't know yet. Things like a limited-time offer (LTO) launch, a heat wave driving drink sales, a competitor's store closing and sending customers your way, or a viral video about a menu item. For a company like HAVI, serving hundreds or thousands of restaurants, an unchecked forecast causes either painful stockouts (bad press, lost sales, angry franchise owners) or too much inventory (waste — especially bad for cold-chain/perishable product — and cash tied up in cases nobody's buying).

## Business problem being solved

The problem is **getting everyone to agree on one number**, sometimes called "one number planning." Without Demand Planning, Sales thinks demand will be X, Marketing plans a promo assuming Y, Finance budgets for Z, and Supply Chain produces based on whatever the raw math model said. All four numbers are different, and each team makes decisions based on its own number. That leads to either a lot of waste (making too much) or a lot of service failures (making too little).

Demand Planning exists to get these people in a room (in person or online) on a regular schedule, and walk out with **one shared, agreed number** — the consensus forecast — that Supply Planning can build a plan around.

## Business objectives

- Produce a **consensus forecast** that blends the statistical baseline with real business knowledge.
- Reduce forecast bias (always guessing too high or too low) and get more accurate over time.
- Properly plan demand for **new product introductions (NPI)** — products with no sales history.
- Estimate **promotional lift** (the extra sales from a promo) before it happens, not after.
- Keep forecasts at the right **hierarchy level** (item/location/customer) so Supply Planning has useful detail to work with.
- Run a repeatable, well-documented **demand review cycle** so the business isn't just reacting to surprises.

## Where this fits in the end-to-end supply chain

Demand Planning sits at the front of the **Plan** phase. It takes Forecasting's math and turns it into a business-approved number, right before Supply Planning.

```mermaid
flowchart TD
    A[POS / Consumption Data] --> B[Statistical Baseline<br/>Forecasting]
    C[Sales Input] --> D[Demand Review Meeting]
    E[Marketing Promo Calendar] --> D
    F[NPI Launch Plans] --> D
    B --> D
    D --> G[Consensus Demand Plan]
    G --> H[Supply Planning]
    H --> I[Procurement / Manufacturing]
    G --> J[S&OP / IBP Monthly Cycle]
```

Demand Planning is the bridge between "what the data says" and "what the business believes will happen." Everything downstream — supply plans, purchase orders, production schedules, DC allocations — inherits whatever bias or blind spot is baked into that consensus number.

## Stakeholders involved

- **Demand Planning Manager/Analyst** — owns the forecast process and the consensus meeting.
- **Sales / Account teams** — bring customer-specific knowledge (like a franchise group opening five new locations).
- **Marketing** — owns the promo calendar, LTO launches, and ad spend that drives extra sales.
- **Category/Menu strategy teams** — decide what's on the menu and when.
- **Supply Planning** — the direct next step after the consensus number.
- **Finance** — checks the demand plan against revenue/budget targets.
- **Franchisee/Customer operations** — sometimes give local knowledge directly (like a school schedule change affecting a college-town restaurant).

## Inputs

- Statistical baseline forecast (from Forecasting).
- Past POS/sales data by item/location/week.
- Promo and marketing calendars with expected lift guesses.
- New product launch plans and similar past products to compare against.
- Input from Sales/account managers ("customer X is opening 3 new units next quarter").
- Bigger-picture signals (weather, events, competitor activity).

## Outputs

- **Consensus demand plan** by item/location/time period (usually weekly, looking 13-104 weeks ahead).
- Written notes on assumptions and why adjustments were made (important for reviewing later).
- Forecast at the customer/channel level, feeding into S&OP money reconciliation.
- A signal to Supply Planning about demand risk (a range, not just one number).

## Common terminology

- **Consensus forecast** — the one agreed number after everyone reviews it.
- **Forecast hierarchy** — the item/location/customer levels the forecast is built at and rolled up or down through (for example, SKU-DC-week rolls up to Category-Region-Month). A SKU (Stock Keeping Unit) is a unique code for one specific product.
- **Statistical baseline** — the model's raw output, before any human changes it.
- **Demand sensing** — using near-real-time signals (recent sales, weather) to sharpen the short-term forecast.
- **Override / management adjustment** — a human change to the baseline, with a written reason.
- **NPI (New Product Introduction)** — forecasting a product with no sales history, usually by comparing it to a similar past product.
- **Promotional lift** — the extra sales a promo creates, above the normal baseline.
- **Cannibalization** — when a new or promoted item steals sales from other items instead of creating new sales.
- **Demand review / consensus meeting** — the regular meeting (often monthly, sometimes weekly for fast-moving items) where the number gets finalized.
- **Rolling forecast** — a forecast that always looks the same distance ahead (like always 18 months out) instead of resetting each year.

## Important KPIs

| KPI | What it measures |
|---|---|
| Forecast Accuracy (WMAPE) | How close the consensus forecast was to actual sales, weighted by volume |
| Forecast Bias | Whether the forecast tends to run too high or too low |
| Forecast Value Add (FVA) | Whether human changes actually made the forecast better (often they don't!) |
| Promotional Lift Accuracy | How close the predicted promo boost was to the real boost |
| NPI Forecast Accuracy | Accuracy for new items in their first 13-26 weeks |
| Consensus Cycle Time | How long it takes to go from baseline to a signed-off number |

## Common business decisions

- Should the statistical baseline be changed because of an upcoming LTO, or does the model already handle seasonality correctly?
- Which past product should be used to forecast a brand-new item (say, using last year's similar chicken sandwich launch)?
- How much lift should a "buy one get one" promo get, and does it steal sales from another menu item?
- What level of detail should the forecast use — restaurant level, DC cluster, or region — to balance detail against noise?
- When Sales and Marketing disagree on the number, who decides, and what's the process?
- How do you forecast a product being **phased out** versus one that's growing?

## Real-world examples

- **LTO launch**: A fast-food chain plans a 6-week limited-time spicy chicken sandwich. Demand Planning uses last year's similar LTO as a guide, adds extra for this year's bigger ad budget (+15%), and works with Supply Planning to stock extra in week 1, tapering off by week 4. If real demand comes in 30% higher than planned — which happens more than planners would like — the team scrambles to restock fast.
- **Weather-driven demand sensing**: A heat wave hits the Southeast. Demand Planning notices iced drink and salad sales rising above the normal baseline in that area, and manually raises the short-term forecast for the next 1-2 weeks instead of waiting for the model to catch up on its own.
- **New restaurant openings**: A franchise group signs on to open 8 new locations in a growing suburb over two quarters. Since there's no sales history, Demand Planning uses a typical "new store ramp curve" (stores usually build up to full volume over 8-12 weeks) instead of assuming full sales on day one.
- **Consensus conflict**: Marketing wants to assume a national ad campaign will boost sales 20% on a core item. The statistical baseline, based on three years of similar campaigns, suggests 8%. The team agrees on 12% as the number, planning to check and adjust mid-campaign using real week-1 sales.

## Enterprise systems involved

- **SAP IBP for Demand** — widely used for building consensus demand plans and forecast hierarchies.
- **o9 Solutions** — increasingly common for combined demand/supply planning with strong teamwork features.
- **Blue Yonder (JDA) Demand Planning** — an older tool, still heavily used in retail/fast-food distribution for forecasting and consensus.
- **Kinaxis RapidResponse** — used when demand and supply need to be balanced in near real time.
- **Anaplan** — often used for the S&OP money reconciliation layer connected to demand plans.
- **Power BI / Tableau** — dashboards for demand review meetings, bias tracking, and accuracy reports.
- **SAP ECC/S4HANA** — the source of past sales/consumption data.
- **Excel** — still a big part of many demand review workflows, especially for quick promo lift estimates.

## Data flow

```mermaid
sequenceDiagram
    participant POS as POS/Consumption Systems
    participant Stat as Statistical Forecast Engine
    participant DP as Demand Planner
    participant Mktg as Marketing
    participant Sales as Sales/Account Teams
    participant Meeting as Consensus Demand Review
    participant SP as Supply Planning

    POS->>Stat: Historical sales data
    Stat->>DP: Statistical baseline forecast
    Mktg->>DP: Promo calendar + lift assumptions
    Sales->>DP: Customer/account intelligence
    DP->>Meeting: Draft consensus forecast + assumptions
    Meeting->>Meeting: Debate, adjust, document rationale
    Meeting->>SP: Final consensus demand plan
    SP-->>DP: Feasibility feedback (can supply support this?)
```

Notice the loop at the end — Demand Planning isn't a one-way handoff. If Supply Planning says "we can't actually make/ship that much," the consensus number often needs a second look. This is the idea behind "unconstrained vs. constrained demand," covered more in the Supply Planning document.

## Common challenges

- **Forecast Value Add is often negative** — many companies find, once they measure it, that human overrides make the forecast *worse*, not better. That's a hard thing to tell people who "feel" their gut instinct helps.
- **Political forecasting** — Sales inflating numbers so supply never runs short, or Marketing overstating promo lift to justify a bigger budget.
- **Hierarchy mismatch** — forecasting at too fine a level (single restaurant) creates noisy, unreliable numbers. Too broad (national) loses the local detail Supply Planning needs for DC-level decisions.
- **NPI forecasting is naturally uncertain** — no matter how good your comparison product is, the first 4-8 weeks of a launch are often off. The team needs a plan to correct course fast, not just a plan for the first guess.
- **Cannibalization blind spots** — new item launches often get counted as pure extra sales, when really a good chunk comes from existing menu items.
- **Meeting fatigue and rubber-stamping** — if the review meeting turns into a formality where nobody challenges the baseline, the whole point of Demand Planning is lost.

## Best practices

- Track **Forecast Value Add (FVA)** closely — if overrides aren't clearly improving accuracy, that's worth raising as a problem.
- Require a **written reason** for every manual change — "gut feel" won't hold up six months later when someone asks why inventory was wrong.
- Use **comparison-item forecasting with a decay curve** for new products, and check the comparison weekly during the first 4-8 weeks using real sales.
- Keep **baseline demand** and **promotional lift** as separate, addable pieces — it makes checking results after a promo, and measuring cannibalization, much easier.
- Push to build the forecast at the **most detailed level that still makes sense**, then add it up, rather than starting broad and splitting down — this keeps local detail without adding noise.
- Add a **weekly or every-two-weeks demand check** on top of the monthly consensus cycle for fast-moving or perishable items.

## How a Solution Analyst interacts with this topic

- **Requirements gathering**: interviewing demand planners about how they build forecast hierarchies, what reason codes they use for overrides, and how their consensus meetings run — then turning that into system setup (like planning levels in SAP IBP or o9).
- **Master data setup**: building and keeping up the product/location/customer lists the forecast is built and rolled up against. A wrong mapping (like a DC assigned to the wrong region) quietly breaks every forecast rolled up through it.
- **Building override/exception workflows**: setting up approval routing so large manual overrides above a set limit need sign-off (a common request in specs).
- **UAT testing**: checking that when a planner overrides a forecast at the item/DC level, it correctly rolls up to the region/category view without double-counting or losing volume.
- **Troubleshooting**: when a planner says "my forecast disappeared" or "the number doesn't match what I entered," tracking down whether it's a hierarchy mapping issue, a batch job timing issue, or a permissions/workflow issue.
- **Reporting**: building FVA and forecast accuracy dashboards in Power BI/Tableau that feed the monthly demand review.
- **NPI setup**: setting up comparison-item mapping logic in the planning tool for new product launches.

## Common interview/workplace questions

1. **"What's the difference between demand planning and forecasting?"** — Forecasting is the math; demand planning is the process and agreement built around it.
2. **"What is Forecast Value Add and why does it matter?"** — It measures whether human changes actually improve on the math. Many companies find they don't, which raises questions about unchecked overrides.
3. **"How would you forecast demand for a brand-new product with no history?"** — Compare it to a similar past product, adjust for differences in ad spend, distribution, and price, and check it weekly against real sales.
4. **"How do you handle disagreement between Sales and Marketing on a forecast number?"** — Use a documented process with a clear decision-maker (often the Demand Planning lead or S&OP owner) and a reason-code trail.
5. **"What is cannibalization and how do you measure it?"** — It's when a new or promoted item takes sales from existing items instead of adding new sales. Measure it by comparing related items' sales trend before and after launch.
6. **"What forecast hierarchy level would you recommend and why?"** — It depends on the trade-off between detail and noise. Generally, forecast at the most detailed level with stable history, then roll it up.
7. **"Walk me through a time a forecast was very wrong — what would you do?"** — Focus on finding the root cause (bad comparison item, unflagged promo, data lag) and fixing the process, not just placing blame.
8. **"How does Demand Planning feed into S&OP?"** — The consensus demand plan is the main input, checked against supply capability and money targets in the monthly S&OP cycle.

## Summary

Demand Planning is the human, cross-team layer that turns a statistical forecast into a business-owned number the rest of the supply chain can commit resources to. Its real output isn't just a number — it's agreement across teams, written-down reasoning, and a clear trail for why the business believed what it believed. Get this process wrong and every system downstream — supply plans, purchase orders, production schedules — inherits the mistake.

## Related Topics

- [Forecasting](03-Forecasting.md)
- [Supply Planning](04-Supply-Planning.md)
- [Sales and Operations Planning](13-Sales-and-Operations-Planning.md)
- [Integrated Business Planning](14-Integrated-Business-Planning.md)
- [End-to-End Supply Chain](01-End-to-End-Supply-Chain.md)
- [Master Data](16-Master-Data.md)
