# Forecasting

## Overview

If Demand Planning is the meeting where people argue about the number, Forecasting is the math that produces the number they're arguing about. This document covers the statistical engine: the models, the accuracy checks, the error analysis, and the machine learning methods that create the **baseline forecast** — the plain, data-driven starting point before any human changes it.

You don't need to understand this as academic statistics. Think of it as configuration and troubleshooting: which model does the planning tool pick for a given item, why did the forecast suddenly spike, and how do you explain a MAPE number (a common accuracy measure, explained below) to a demand planner who's never seen the formula.

## Why this matters

Every override, every consensus meeting, every supply plan downstream is only as good as the baseline it started from. If the math model is a bad fit — say it misses a fast-food chain's Friday/weekend sales spike, or it can't tell that a promo shipment two months ago was a one-time bulk order, not a real pattern — the whole downstream chain inherits that mistake. Solution Analysts often have to explain *why* a forecast looks wrong, which means understanding what method created it and what it assumes.

## Business problem being solved

Forecasting solves the problem of **turning messy historical data into a usable, numbered estimate of future demand**, at a level of accuracy a human scanning a spreadsheet can't match. This matters especially across tens of thousands of item-location pairs. A DC-level distributor can easily have 500+ SKUs (Stock Keeping Units — unique codes for each product) across 30+ DCs, meaning over 15,000 forecast numbers to generate every week.

It also solves the problem of **measuring uncertainty and error** — not just "what will demand be" but "how wrong are we likely to be, and in which direction." That's what lets Supply Planning set the right safety stock, and lets Demand Planning know where to focus its attention.

## Business objectives

- Produce an accurate, low-bias **statistical baseline forecast** at the item/location/week level.
- Correctly model **seasonality** (weekly, monthly, holiday patterns) specific to the business. Fast-food traffic patterns look very different from, say, industrial parts distribution.
- Factor in **causes** (price changes, promos, weather) where they clearly drive sales.
- Keep measuring and improving **forecast accuracy** (MAPE/WMAPE, explained below) and watch for **bias**.
- Flag items where the model can't be trusted (new items, wildly uneven demand) so they get handled differently, like comparison-item forecasting or a safety-stock-only approach.

## Where this fits in the end-to-end supply chain

Forecasting sits inside the **Plan** phase, feeding straight into Demand Planning's review process, which then feeds Supply Planning.

```mermaid
flowchart LR
    A[Historical Demand Data<br/>POS/Shipments] --> B[Data Cleansing<br/>outlier removal]
    B --> C{Model Selection}
    C -->|Stable, trending| D[Exponential Smoothing /<br/>Holt-Winters]
    C -->|Erratic/intermittent| E[Croston's Method]
    C -->|Causal drivers exist| F[Regression / Causal Model]
    C -->|Large-scale, complex patterns| G[Machine Learning<br/>Gradient Boosting, Neural Nets]
    D --> H[Statistical Baseline Forecast]
    E --> H
    F --> H
    G --> H
    H --> I[Demand Planning<br/>Consensus Review]
    I --> J[Supply Planning]
```

Forecasting is purely math — it doesn't make business judgment calls. It hands its best estimate, plus a margin of error, to the people in Demand Planning, who add judgment.

## Stakeholders involved

- **Forecast Analysts / Data Scientists** — build, tune, and watch the statistical/ML models.
- **Demand Planners** — use the baseline and decide whether to override it.
- **IT/Solution Analysts** — set up forecast model settings and hierarchies in the planning tool, and fix data feeding the models.
- **Supply Planning** — uses the forecast plus its error range to set safety stock.
- **Finance** — watches forecast bias trends, since guessing too high consistently means writing off excess inventory.

## Inputs

- Past demand/shipment/POS data (usually 2-3+ years where it exists).
- Calendar data (holidays, day-of-week patterns, fiscal calendar).
- Promo history and flags (was this spike a promo or normal sales?).
- Outside data: weather, local events, price changes, competitor activity.
- Item and location details (used for grouping similar items in ML models — for example, all frozen appetizer SKUs behave alike).

## Outputs

- Statistical baseline forecast by item/location/time period.
- Forecast confidence ranges (P50, P90 — statistical terms for "50% likely" and "90% likely" outcomes).
- Forecast accuracy and bias reports (MAPE, WMAPE, bias %).
- Exception flags (items with uneven demand, too little history, or a model that failed).

## Common terminology

- **Moving Average** — the simplest method; averages the last few periods. Good for steady demand, bad at catching trend or seasonality.
- **Exponential Smoothing (Single/Double/Triple / Holt-Winters)** — gives more weight to recent periods; the "triple" version (Holt-Winters) explicitly models level, trend, and seasonality together.
- **Seasonality** — a repeating pattern tied to the calendar (iced drink demand spikes every summer; breakfast items dip on weekends for office-area restaurants).
- **Trend** — a longer-term rise or fall, separate from seasonality.
- **Causal/Regression models** — forecasting using outside factors (price, weather, ad spend) instead of just past patterns.
- **Machine Learning forecasting** — methods like gradient boosting (XGBoost/LightGBM) or neural networks that catch complex patterns across many items/locations at once; common in tools like o9, Blue Yonder, and Kinaxis.
- **Croston's Method** — a special method for uneven, occasional demand (like a rarely-ordered specialty ingredient), where normal smoothing fails because there are many zero-demand periods.
- **MAPE (Mean Absolute Percentage Error)** — the average size of the forecast error as a percent of actual demand. Easy to understand, but breaks down (near-zero math) for low-volume items.
- **WMAPE (Weighted MAPE)** — MAPE weighted by volume, so high-volume items count more. This is usually the preferred metric because tiny-volume items can't skew it.
- **Bias** — when the forecast is consistently too high or too low, not just "wrong" randomly.
- **Forecast error analysis** — figuring out *why* a forecast missed: a bad model, an unflagged promo, a data problem, or a real demand shock.
- **Override management** — the process (closely tied to Demand Planning) for tracking, approving, and measuring the effect of manual changes to the baseline.
- **Outlier/anomaly cleansing** — removing one-time spikes (a bulk order, a data entry mistake) from history before they confuse the model's learned pattern.

## Important KPIs

| KPI | What it measures | Notes |
|---|---|---|
| MAPE | Average absolute % error | Skewed by low-volume items |
| WMAPE | Volume-weighted % error | The preferred standard |
| Forecast Bias | Whether errors lean one direction | Ongoing bias points to a bigger model or process issue |
| Forecast Accuracy (1-WMAPE) | WMAPE flipped around, often shown to leaders as "accuracy %" | |
| Tracking Signal | Bias building up over time compared to error size | Flags when a model needs re-tuning |
| Forecast Value Add (FVA) | Whether human overrides helped or hurt vs. the baseline | See the Demand Planning document |

## Common business decisions

- Which method should be the default for a type of item (like Holt-Winters for core menu items with clear weekly patterns, versus Croston's for a rarely-ordered specialty sauce)?
- At what point does forecast error mean an item should move to a different strategy (like simple safety-stock/reorder-point management) because the statistical signal is too weak?
- How far back should history be used, and should a known one-time event (like a COVID demand crash or a regional plant shutdown) be excluded or down-weighted?
- Should the company invest in machine learning forecasting, and is the accuracy gain worth the added complexity and "black box" feel for planners who need to trust and read the output?
- How should forecast error/bias be traced — a data issue, a model issue, or a real unflagged event — to decide where to spend improvement effort?

## Real-world examples

- **Weekly seasonality**: A regional DC forecasting frozen fries for its restaurants sees a steady Friday-Saturday spike (about 35% above weekday average) tied to weekend traffic. A simple moving average would flatten this out and under-forecast weekends every single time. Holt-Winters (or an ML model trained on day-of-week patterns) catches it correctly.
- **Promo contamination**: Three months ago, a distributor ran a one-time bulk-buy deal that tripled case orders for one week. If nobody flags and removes that spike, the model "learns" it as a normal pattern and inflates every future forecast at that time of year — a common and very real forecasting bug.
- **Intermittent demand**: A specialty allergen-friendly bun is ordered by only a few DCs, occasionally, in small amounts. Standard smoothing produces nonsense forecasts (near zero with wild swings). Croston's method — which separately models the *size* of orders and the *gap* between orders — handles this much better.
- **Forecast bias caught by tracking signal**: A DC's chicken product forecast has been under-forecasting by about 8% for six weeks straight. Each week alone looks like normal noise, but the tracking signal (a running total of the bias) flags a real, ongoing pattern. It turns out a new cooking method reduced waste, meaning more finished product per case of raw chicken — quietly raising the real demand pattern at that DC.
- **ML forecasting catching cross-item cannibalization patterns**: A machine learning model trained across the whole menu can learn that when a new limited-time item launches, several existing sandwiches consistently dip by a predictable amount — something a single-item model would never catch on its own.

## Enterprise systems involved

- **Blue Yonder (JDA) Demand Planning** — a classic forecasting engine with a library of models it auto-picks per item.
- **o9 Solutions** — a modern platform blending statistical and ML-based forecasting.
- **Kinaxis RapidResponse** — a planning platform with forecasting built into broader supply planning.
- **SAP IBP for Demand** — statistical forecasting settings (exponential smoothing, Croston's, etc.) configurable per product/location.
- **Anaplan** — sometimes used for forecast rollup/adjustment layers, less often for the core math engine.
- **Python/R-based custom ML pipelines** — common at larger companies building their own forecasting models outside the standard tool, often run through Azure ML/Databricks and fed back into the planning system.
- **Power BI / Tableau** — accuracy, bias, and error-analysis dashboards.

## Data flow

```mermaid
sequenceDiagram
    participant Hist as Historical Data Warehouse
    participant Cleanse as Data Cleansing/Outlier Removal
    participant Engine as Forecast Engine (Stat/ML)
    participant Eval as Accuracy/Bias Monitoring
    participant DP as Demand Planning

    Hist->>Cleanse: Raw sales/shipment history
    Cleanse->>Cleanse: Flag & adjust one-time events, promos
    Cleanse->>Engine: Cleansed history + causal factors
    Engine->>Engine: Auto-select best-fit model per item/location
    Engine->>Eval: Generated baseline forecast
    Eval->>Eval: Backtest against holdout period, compute WMAPE/bias
    Eval->>DP: Baseline forecast + accuracy/error metrics
    DP-->>Engine: Feedback on systemic misses (triggers re-tuning)
```

## Common challenges

- **Bad data in, bad forecast out** — missing shipment records, duplicate transactions, or DC location code changes quietly break the history and confuse the model.
- **One-time events looking like patterns** — bulk orders, stockouts (which *hide* real demand by suppressing it), and data migration cutovers all distort history if nobody flags them.
- **New/short-history items** — normal models need enough history to spot seasonality (often 2+ years). Newer items need comparison-based or judgment-based approaches instead.
- **Intermittent/lumpy demand** — normal smoothing methods do poorly on low-frequency, uneven items; they need special methods.
- **Leaning on one accuracy metric too much** — MAPE alone can mislead for low-volume items; always pair it with WMAPE and bias.
- **ML models are hard to explain** — a demand planner who doesn't understand why the model gave a number is more likely to override it unnecessarily, and often make it worse (see Forecast Value Add in the Demand Planning document).
- **Stockout-driven demand suppression** — if a restaurant was out of stock and lost sales, that lost demand usually isn't recorded anywhere. This makes the next forecast under-guess, based on an artificially low number that was really a supply failure.

## Best practices

- Always **clean history for known one-time events** (promos, stockouts, data errors) before feeding it to the model. Tag these events directly in the system instead of hoping the model figures it out.
- **Group items by demand pattern** (stable/seasonal/intermittent/new) and use the right method for each group, rather than one method for everything.
- Track **WMAPE and bias together** — a low WMAPE with steady bias is still a problem, since it means the errors lean one way instead of being random.
- Use **backtesting** (holding out recent periods and checking how the model would have done) before trusting a new model or setting change in production.
- Keep a **written list of known anomalies** (known promos, known stockouts, known bulk orders) that data teams and forecasters can reuse each cycle.
- When adding ML models, keep a **statistical baseline running alongside it** for a while so planners can compare and build trust before fully switching over.

## How a Solution Analyst interacts with this topic

- **Configuring forecast profiles**: setting model parameters (smoothing settings, seasonality profiles, which model applies to which item group) in tools like SAP IBP or Blue Yonder.
- **Data quality troubleshooting**: investigating why a forecast looks wrong, tracing back to a data feed gap, a duplicate transaction, or an unflagged promo spike in history.
- **Building accuracy/bias reporting**: creating WMAPE and bias dashboards (often in Power BI) split by item category, DC, or planner, used in demand review meetings.
- **Backtesting support**: helping the forecasting/data science team check new models against past holdout periods before go-live.
- **Master data setup**: making sure item and location hierarchies used to roll up or break down the forecast are mapped correctly. A wrong mapping quietly breaks how forecasts add up or split.
- **Documenting exception handling**: writing specs for how the system should flag and route low-confidence or new items to different forecasting treatment.
- **UAT**: checking that when historical data is corrected (like removing an outlier), the forecast recalculates correctly across all affected periods and levels.

## Common interview/workplace questions

1. **"What's the difference between MAPE and WMAPE, and why does it matter?"** — MAPE treats every item equally no matter its volume, and breaks down for near-zero-demand items. WMAPE weights by volume and is the standard.
2. **"How would you forecast an item with highly intermittent demand?"** — Croston's method or similar, which models demand size and timing gaps separately instead of treating zero-periods as noise.
3. **"What causes forecast bias, and how would you diagnose it?"** — A steady one-direction error. Diagnose it with the tracking signal, then find the root cause (wrong model, unflagged event, real shift in demand).
4. **"How do you handle a known one-time spike (e.g., a bulk promotional order) in historical data?"** — Flag and remove it from the training data so the model doesn't learn it as a normal pattern.
5. **"When would you use a causal/regression model instead of time series smoothing?"** — When a clear outside driver (price, weather, ad spend) explains more of the change than past patterns alone.
6. **"What's demand suppression from a stockout, and why does it matter for forecasting?"** — Recorded sales understate true demand when the product wasn't available. Missing this causes ongoing under-forecasting.
7. **"How would you validate a new forecasting model before rolling it out?"** — Backtest against holdout periods, compare WMAPE/bias against the current model, and run both in parallel before switching.
8. **"How do you decide if a manual override actually helped?"** — Forecast Value Add analysis, comparing post-override accuracy to what the unadjusted baseline would have gotten.

## Summary

Forecasting is the math engine underneath Demand Planning. It turns messy historical data into a solid baseline number, using the method that fits each item's demand pattern (stable, seasonal, intermittent, cause-driven, or ML-modeled). Its real value isn't just the number — it's a number with known, tracked error (WMAPE, bias), so the business knows how much to trust it and where to improve. As a Solution Analyst, you'll spend a lot of time here on data quality, model setup, and turning "the forecast looks wrong" into an actual root cause.

## Related Topics

- [Demand Planning](02-Demand-Planning.md)
- [Supply Planning](04-Supply-Planning.md)
- [Supply Chain KPIs](18-Supply-Chain-KPIs.md)
- [Master Data](16-Master-Data.md)
- [Sales and Operations Planning](13-Sales-and-Operations-Planning.md)
