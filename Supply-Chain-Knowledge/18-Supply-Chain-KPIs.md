# Supply Chain KPIs

## Overview

KPIs (Key Performance Indicators) are how a supply chain organization proves — to itself, its clients, and its leadership — that the operation is actually working. Everything else in this wiki (demand planning, procurement, warehouse operations, transportation) is ultimately judged against a small set of numbers: did the order arrive on time and complete, was the forecast accurate, did inventory move fast enough, did it cost what it should. In a HAVI-style 3PL (third-party logistics company) serving a QSR (quick-service restaurant) chain like McDonald's, these numbers aren't just for show. They're often written directly into the client contract as SLAs (Service Level Agreements), with money attached — penalties or bonuses.

For a Solution Analyst, KPIs aren't just something you report after the fact. They're the lens you should use while you configure systems and fix issues. A "why is OTIF (On-Time-In-Full) down 3 points this month" investigation is one of the most common assignments you'll get. Answering it well means knowing both the metric's exact definition and the real operational story behind it.

## Why this matters

Two companies can run the "same" supply chain process and get very different results, because they measure — and therefore manage — different things. If you optimize for cost-per-case without watching fill rate, you'll eventually starve a DC of the safety stock it needs and hurt your service levels. If you chase forecast accuracy overall without watching bias (a steady lean one direction), you can hit your MAPE (Mean Absolute Percentage Error) target while still consistently over- or under-forecasting in a way that quietly damages your inventory.

KPIs also matter because they're the shared language between operations, planning, finance, and the client. A Solution Analyst who can speak fluently in OTIF, fill rate, forecast bias, and inventory turns — and who understands how a system setting (like a safety stock rule or an EDI batch window) actually moves those numbers — is far more valuable than one who only understands the systems on their own.

## Business problem being solved

Without a clear KPI framework, companies fall into two traps: they either fly blind (no visibility into whether the operation is really performing, until a client complains or costs spike), or they drown in vanity metrics that look good on a dashboard but don't connect to what actually matters to the customer or the business.

A well-designed KPI framework fixes this by defining a focused set of metrics that (a) truly reflect customer experience and cost efficiency, (b) can be measured consistently and traced back to their cause, and (c) connect logically from big-picture executive goals down to the daily numbers that frontline teams and systems actually control.

## Business objectives

- Provide a clear, consistent way to measure whether the supply chain is meeting customer promises (on-time, complete, accurate orders).
- Enable proactive management — catching a decline before it becomes a client-facing crisis.
- Align planning, procurement, warehousing, and transportation toward shared goals instead of each optimizing for itself.
- Support contract SLA management with clients (common in 3PL/logistics-outsourcing relationships like HAVI's with QSR chains).
- Enable root cause analysis and steady improvement by breaking big-picture KPIs down into their operational drivers.
- Provide the basis for setting realistic, agreed-upon performance targets between the company and its clients or internal teams.

## Where this fits in the end-to-end supply chain

KPIs aren't a stage in the supply chain. They're the measurement layer across every stage, from demand forecasting through last-mile delivery. They roll up from detailed operational numbers (was this specific pallet picked correctly) to big-picture executive numbers (total cost to serve as a percentage of revenue).

```mermaid
flowchart TB
    subgraph Executive Level
        E1[Total Cost to Serve %]
        E2[Overall OTIF %]
        E3[Inventory Turns]
        E4[Customer Satisfaction / NPS]
    end
    subgraph Tactical / Functional Level
        T1[Forecast Accuracy / MAPE / Bias]
        T2[Fill Rate by DC]
        T3[Transportation Cost per Unit]
        T4[DC Labor Productivity]
        T5[Perfect Order Rate]
    end
    subgraph Operational / Daily Level
        O1[Pick Accuracy %]
        O2[On-Time Departure %]
        O3[Order Cycle Time]
        O4[Truck Fill / Cube Utilization]
        O5[Case Fill Rate by SKU]
        O6[Receiving Dock-to-Stock Time]
    end

    O1 --> T5
    O2 --> T3
    O3 --> T5
    O4 --> T3
    O5 --> T2
    O6 --> T4

    T1 --> E3
    T2 --> E2
    T3 --> E1
    T4 --> E1
    T5 --> E2
    T5 --> E4
```

## Stakeholders involved

- **Solution Analysts** — build and maintain KPI reports/dashboards, investigate root causes when KPIs miss target.
- **Operations leadership (DC managers, transportation managers)** — accountable for operational-level KPI results.
- **Supply chain / S&OP leadership** — own tactical and strategic KPI outcomes and trade-off decisions.
- **Client/customer supply chain teams** — help define SLAs and KPI targets, review performance in business reviews (common in 3PL contracts).
- **Finance** — checks cost-related KPIs (cost to serve, transportation cost per unit) and their financial impact.
- **Demand/Supply Planners** — accountable for forecast accuracy and its knock-on effect on inventory and fill rate KPIs.
- **IT/BI teams** — build and maintain the data pipelines and dashboard tools behind the numbers.
- **Executive leadership** — reviews the rolled-up strategic KPIs for board/investor/client reporting.

## Inputs

- Transaction data from ERP, WMS, TMS (orders, shipments, receipts, inventory movements)
- Forecast data from planning systems (for accuracy/bias calculations)
- Master data (item, location, customer) needed to break down KPI results correctly
- Cost data from finance (freight invoices, labor costs, warehousing costs)
- Client-agreed SLA definitions and targets
- Outside benchmark data (industry standards for OTIF, inventory turns, etc.)

## Outputs

- KPI dashboards and scorecards (daily, weekly, monthly, quarterly)
- Root cause reports and corrective action plans when targets are missed
- Client business review presentations
- Internal performance reviews tied to bonus pay
- Trend reports supporting budget and target-setting discussions
- Alerts/exception reports flagging KPIs moving outside an acceptable range

## Common terminology

- **OTIF (On-Time-In-Full)** — the percentage of orders delivered both on time and complete (full quantity, correct items). Often the headline client-facing metric in food service distribution.
- **Fill Rate** — the percentage of ordered quantity actually shipped/delivered from available inventory, without a backorder or substitution.
- **Perfect Order Rate** — the percentage of orders that are on time, complete, damage-free, and billed correctly. A stricter combined metric than OTIF alone.
- **Forecast Accuracy / MAPE (Mean Absolute Percentage Error)** — measures how close the forecast was to actual demand. A lower MAPE means a more accurate forecast.
- **Forecast Bias** — measures a steady lean in one direction (consistently over- or under-forecasting), separate from MAPE, which only measures the size of the error, not its direction.
- **Inventory Turns** — how many times inventory is sold and replenished over a period. Higher turns usually mean efficient inventory use (with some nuance for perishable/cold chain goods).
- **Order Cycle Time** — the time from order placement to delivery.
- **Cost-to-Serve** — the total supply chain cost (warehousing, transportation, handling) charged per customer, channel, or order, used to see true profitability.
- **DC Productivity Metrics** — e.g., cases picked per labor hour, dock-to-stock time, used to manage warehouse labor efficiency.
- **Transportation Cost per Unit/Case/Mile** — freight cost measured against volume or distance, used for cost trend analysis and carrier negotiations.
- **Case Fill Rate vs. Order Fill Rate vs. Line Fill Rate** — different levels of detail for fill rate (by case quantity, by whole order, by order line), each telling a different story.
- **SLA (Service Level Agreement)** — contractually defined KPI targets and consequences (bonus/penalty) agreed with a client.
- **Scorecard** — a structured, often weighted summary of several KPIs used for regular performance review.

## Important KPIs

- **OTIF (On-Time-In-Full)** — the flagship customer-facing service metric. Usually targeted at 95%+ in QSR distribution, with financial penalties below that in many 3PL contracts.
- **Forecast Accuracy (1-MAPE) and Bias** — a foundational planning metric; poor accuracy flows into every downstream inventory and service metric.
- **Inventory Turns / Days on Hand** — balances working capital efficiency against stockout risk; especially sensitive for perishable/cold chain items.
- **Fill Rate (Case, Line, and Order level)** — measures product availability; often broken down by DC, customer, or item category to find where shortages concentrate.
- **Order Cycle Time** — the end-to-end speed of the fulfillment process.
- **Perfect Order Rate** — the strictest combined service metric, adding on-time, complete, damage-free, and accurate invoicing together.
- **Cost-to-Serve** — total logistics cost as a percentage of revenue or per unit shipped; used to judge profitability by customer/channel.
- **DC Productivity (cases/hour, dock-to-stock time)** — operational efficiency metric for warehouse labor management.
- **Transportation Cost per Case/Mile** — tracks freight efficiency and trend, important since transportation is often the biggest controllable cost.
- **Damage/Claims Rate** — percentage of shipments with product damage, especially important in cold chain and fragile packaging categories.

## Common business decisions

- Where to set KPI targets that are ambitious but achievable, and how to negotiate those targets with a client during contract renewal.
- How to weight a combined scorecard (e.g., is OTIF worth more than cost-to-serve in an overall rating?).
- Whether a KPI miss is a systemic issue (e.g., ongoing forecast bias) or a one-off event (e.g., a single severe weather disruption), which decides whether a corrective action plan or a one-time exception makes sense.
- Which KPIs to break down by (DC, customer, item category, carrier) to make root cause analysis useful rather than just descriptive.
- How to balance competing KPIs — for example, chasing a higher fill rate by holding more safety stock directly hurts inventory turns and cost-to-serve targets.
- Whether to build a KPI directly into an automated system alert (e.g., auto-flag when case fill rate for a DC drops below 90%) versus relying on periodic manual review.
- How much detail to show the client in shared dashboards versus what stays internal for root-cause work.

## Real-world examples

- **An OTIF miss traced to a systemic cause**: A DC's OTIF drops from 96% to 89% over a month. Investigation (a classic Solution Analyst task) shows the "in-full" part is the driver, not "on-time" — and digging further shows a specific supplier's repeated short-shipments on a key packaging item is the real cause, not a transportation or warehouse issue. The fix is a supplier performance conversation, not a DC operations fix.
- **Forecast accuracy looks fine, but bias hides a real problem**: Overall MAPE for a region looks acceptable at 18%, within target. But a bias check shows the forecast has been consistently 10% low for three straight months for a growing menu item, meaning the "good-looking" overall number is hiding a steady under-forecast that's driving repeated stockouts on that item.
- **Inventory turns improve, but it's a false win**: A DC manager proudly reports inventory turns improved 15% quarter over quarter. A closer look shows this happened because safety stock was cut too thin, which shows up two months later as a declining fill rate and a spike in emergency shipments — the savings on inventory cost are more than wiped out by higher transportation cost. This is a classic cross-KPI trade-off a Solution Analyst needs to flag, not just report.
- **Cost-to-serve reveals an unprofitable customer segment**: A cost-to-serve analysis by customer/channel shows that small, low-volume delivery locations are being served at a loss once true delivery cost is counted, even though their order fill rate and OTIF look fine. This prompts a conversation about minimum order sizes or delivery frequency for that segment.
- **Perfect order rate exposes an invoicing issue, not a fulfillment issue**: A client complains that "perfect order rate" is declining, but investigation shows on-time, in-full, and damage-free rates are all stable. The decline is entirely from invoice accuracy errors caused by an outdated pricing record — tying back directly to a master data cause.

## Enterprise systems involved

- **SAP ECC / S/4HANA (SD, MM modules)** — source of order, delivery, and billing data behind OTIF, fill rate, and invoicing accuracy metrics.
- **WMS: Manhattan Associates, Blue Yonder** — source of pick accuracy, dock-to-stock time, and DC productivity data.
- **TMS: SAP TM, Oracle TMS, project44** — source of on-time delivery, transit time, and transportation cost data.
- **Planning systems: o9, Kinaxis, Blue Yonder, SAP IBP** — source of forecast accuracy and bias calculations, and the driver behind inventory turns performance.
- **Data Warehouse: Snowflake, Azure Synapse, Databricks** — combines data from ERP, WMS, TMS, and planning systems into one model for KPI calculation.
- **Power BI / Tableau** — the main dashboard/scorecard layer used for daily, weekly, and monthly KPI reviews and client business reviews.
- **Excel** — still widely used in practice for quick root cause analysis and client-specific report formats, despite formal BI tools.

## Data flow

```mermaid
flowchart LR
    A[ERP - Orders, Deliveries, Billing] --> D[Data Warehouse\nSnowflake / Synapse]
    B[WMS - Pick, Pack, Ship Events] --> D
    C[TMS - Transit & Delivery Events] --> D
    P[Planning System - Forecast vs Actual] --> D
    D --> E[KPI Calculation Layer\nDefinitions, Business Rules]
    E --> F[Power BI / Tableau Dashboards]
    F --> G[Daily Ops Review]
    F --> H[Monthly Scorecard]
    F --> I[Quarterly Client Business Review]
    E --> J[Exception Alerts\nKPI Below Threshold]
    J --> K[Root Cause Investigation]
    K --> L[Corrective Action Plan]
```

## Common challenges

- **Different metric definitions across systems or teams** — e.g., one team measures fill rate at the order level, another at the case level, and leadership compares numbers that aren't actually comparable.
- **Data delays or gaps** — a KPI dashboard is only as good as the data feeding it; a stalled interface (see [Enterprise Systems](17-Enterprise-Systems.md)) can quietly distort a KPI trend.
- **Vanity metrics vs. actionable metrics** — tracking something because it's easy to measure, not because it leads to a decision.
- **Cross-KPI trade-offs going unnoticed** — teams optimizing their own local metric (e.g., DC labor cost) in a way that damages a shared metric (e.g., OTIF) elsewhere.
- **Target-setting politics** — clients wanting stricter SLAs than are realistic to run, or internal teams setting easy targets to guarantee they hit bonus thresholds.
- **Attribution difficulty** — when an order is late, figuring out whether the cause is forecasting, procurement, warehouse, or transportation often needs cross-system investigation, not just a glance at a dashboard.
- **Over-aggregation hiding problems** — a healthy-looking regional or company-wide average masking a badly underperforming DC or customer segment.
- **Seasonality and one-off disruptions distorting trends** — a real weather event or holiday spike can look like a systemic decline if not adjusted for.

## Best practices

- Define every KPI with a clear, written calculation method (what counts in the numerator and denominator, what's included or excluded) so it's consistent across teams and time.
- Always pair a rate metric (MAPE, fill rate) with a direction/bias metric where relevant — the overall number alone can hide systemic problems.
- Build drill-down into dashboards (region to DC to customer to SKU) so a KPI miss can be diagnosed, not just observed.
- Tell apart leading indicators (forecast accuracy, on-time carrier pickup) from lagging indicators (OTIF, cost-to-serve) — leading indicators give earlier warning.
- Set targets together with the teams accountable for them, and revisit targets regularly as the business and network change.
- Watch for KPI trade-offs directly (inventory turns vs. fill rate, cost-to-serve vs. service level) instead of managing each metric alone.
- Automate exception alerts for KPIs crossing a threshold instead of relying only on periodic manual review.
- Adjust for known disruptions (holidays, weather, promotions) when doing trend analysis, but don't use this as an excuse to explain away real systemic issues.

## How a Solution Analyst interacts with this topic

KPI work is one of the most visible, high-value things a Solution Analyst does:

- **Dashboard/report building** — designing and maintaining Power BI/Tableau dashboards that pull from the data warehouse, defining calculated measures for OTIF, fill rate, forecast accuracy, and other core metrics.
- **Metric definition governance** — writing down exactly how each KPI is calculated (which order statuses count, how partial shipments are treated, what counts as "on time") so different teams aren't unknowingly comparing different things.
- **Root cause analysis when a KPI misses target** — a constant, hands-on task: pulling data across ERP, WMS, and TMS to figure out whether an OTIF decline is a forecasting issue, a supplier short-ship issue, a DC pick error, or a carrier transit issue.
- **Client/business review support** — preparing the analysis and story behind monthly or quarterly scorecards presented to client stakeholders (very common in a 3PL/HAVI-style setup where KPIs are tied to contractual SLAs).
- **Target-setting support** — providing historical performance data and trend analysis to inform realistic (but ambitious) target talks for the next contract period or fiscal year.
- **Exception monitoring setup** — setting up automated alerts/thresholds so a KPI breach triggers a notification instead of being found days later during a scheduled review.
- **Cross-functional translation** — explaining to operations teams what's actually driving a metric, in terms they can act on, and explaining to leadership what a metric means for the business, in strategic terms they can act on.
- **System configuration tie-back** — recognizing when a KPI problem is actually a system setup or master data issue (e.g., an outdated pricing record causing a "perfect order rate" miss that isn't really a fulfillment failure at all).

## Common interview/workplace questions

1. **"What's the difference between OTIF and Perfect Order Rate?"** — OTIF measures on-time and in-full delivery. Perfect Order Rate is stricter, typically adding damage-free and invoice-accuracy conditions on top of on-time-in-full.
2. **"Explain the difference between forecast accuracy (MAPE) and forecast bias, and why you need both."** — MAPE measures the size of the forecast error regardless of direction. Bias measures whether the forecast systematically over- or under-predicts. A good MAPE can hide a steady bias that's quietly causing chronic over- or under-stock.
3. **"OTIF dropped 5 points last month — how do you investigate it?"** — Break OTIF into its parts (on-time vs. in-full), break it down by DC/customer/SKU to find where the decline concentrates, and trace the cause across supplier performance, warehouse execution, and transportation data before concluding.
4. **"How would you improve inventory turns without hurting fill rate?"** — Look at improving forecast accuracy and safety stock logic (e.g., service-level-based dynamic safety stock) instead of simply cutting stock levels across the board, which risks trading one KPI for another.
5. **"What's cost-to-serve, and why does it matter beyond just tracking total logistics cost?"** — It charges true supply chain cost to a specific customer, channel, or order, revealing profit differences that an overall cost number would hide — useful for pricing, contract, and network design decisions.
6. **"How do you decide what KPIs should be part of a client-facing scorecard versus internal-only metrics?"** — Client-facing metrics should reflect what the customer experiences and what's contractually agreed (OTIF, fill rate). Internal metrics can be more detailed diagnostic tools (e.g., pick accuracy, dock-to-stock time) used to manage the operation behind the scenes.
7. **"Give an example of two KPIs that can be in tension with each other."** — Inventory turns vs. fill rate (leaner inventory boosts turns but risks stockouts); cost-to-serve vs. service level (cutting cost can hurt service); DC labor productivity vs. pick accuracy (rushing pickers can increase errors).
8. **"How would you handle a situation where a client wants a stricter SLA target than you believe is operationally achievable?"** — Present historical performance data and root cause drivers, propose a realistic phased improvement plan with interim targets, and be upfront about what operational or system investment would be needed to hit the stricter target.

## Summary

KPIs are how a supply chain organization turns day-to-day operational work into a language that operations, planning, finance, and clients can all judge against. OTIF, fill rate, forecast accuracy/bias, inventory turns, cost-to-serve, and perfect order rate aren't separate numbers. They connect from big-picture executive goals down to daily operational metrics, and they often trade off against each other in ways that need judgment, not just measurement. Solution Analysts sit at the center of this: building the dashboards, defining the metrics precisely, and doing the cross-system root cause analysis that turns "the number is down" into "here's why, and here's what to do about it."

## Related Topics

- [Master Data](16-Master-Data.md)
- [Enterprise Systems](17-Enterprise-Systems.md)
- [Demand Planning](02-Demand-Planning.md)
- [Forecasting](03-Forecasting.md)
- [Inventory Management](05-Inventory-Management.md)
- [Solution Analyst Handbook](19-Solution-Analyst-Handbook.md)
