# Enterprise Systems

## Overview

Every supply chain process in this wiki — demand planning, procurement, warehouse operations, transportation — runs inside a set of business software systems. Knowing which system does what, which system is the trusted source for which data, and how the systems talk to each other, is the single most important technical skill for a Solution Analyst. You'll spend a lot of time in tickets, specs, and testing sessions that all come down to: "system A says X, system B says Y, which one is right, and why did the connection between them break?"

In a large operation like a HAVI-style 3PL (third-party logistics company) managing supply chain for a QSR chain, the setup usually includes an ERP (Enterprise Resource Planning) as the main system of record, an APS (Advanced Planning System) layer on top for forecasting and supply planning, a WMS (Warehouse Management System) running the DC floor, a TMS (Transportation Management System) managing freight and routes, and a BI (Business Intelligence) reporting layer that pulls data from all of them together for people to use. No single system is "the whole truth" by itself — the truth lives in how they connect.

## Why this matters

A Solution Analyst who doesn't understand the systems landscape ends up chasing symptoms instead of causes. A missing sales order in the WMS could be an EDI failure, a master data block in the ERP, a credit hold, or a timing issue in a batch job. You can't figure out which without knowing the path that data took to get there. This is also where a lot of your actual work lives: writing specs for interface changes, watching EDI/API queues, setting up workflow rules, and running tests when any of these systems gets upgraded or a new interface gets built.

## Business problem being solved

Large supply chain companies can't run on one single system. No single vendor's software is best at ERP, warehouse execution, transportation planning, demand forecasting, and financial reporting all at once. So the standard approach is a **best-of-breed landscape**: specialized systems for specialized jobs, connected together. This gives deep capability in each area, but creates a new problem: keeping data consistent across systems built by different vendors, with different data models, updating at different times.

Enterprise systems architecture — and the integration layer connecting the pieces — exists to solve that problem. It makes sure an order entered in the ERP flows correctly into the WMS for picking, the TMS for shipping, and the BI layer for reporting, without manual re-typing and without data falling out of sync.

## Business objectives

- Give each function (planning, execution, finance) software built for its own complexity, instead of forcing everything into one generic system.
- Keep a clear "system of record" for each data type so there's no confusion about which system wins in a conflict.
- Enable real-time or near-real-time connections so operational decisions (like DC labor planning or truck dispatch) use current data.
- Cut down on manual, error-prone re-typing of data between systems.
- Support growth — letting the company swap out or upgrade one piece (e.g., replace an old WMS with Manhattan) without rebuilding everything else.
- Provide one shared reporting/BI layer so leadership isn't piecing together spreadsheets from five different systems.

## Where this fits in the end-to-end supply chain

Enterprise systems aren't a "stage" in the supply chain. They're the platform underneath every stage, from demand planning through delivery and invoicing. Every process in this wiki (forecasting, procurement, warehouse ops, transportation) runs inside one or more of these systems, and every KPI is measured by pulling data out of them.

```mermaid
flowchart TB
    subgraph Planning Layer
        APS[APS / Planning System\no9, Kinaxis, Blue Yonder, SAP IBP]
    end
    subgraph System of Record
        ERP[ERP\nSAP ECC / S4HANA / Oracle SCM Cloud\nMM - SD - PP modules]
        MDG[MDG / MDM\nMaster Data Governance]
    end
    subgraph Execution Layer
        WMS[WMS\nManhattan Associates / Blue Yonder]
        TMS[TMS\nSAP TM / Oracle / project44]
    end
    subgraph Integration Layer
        MW[Middleware / iPaaS\nBoomi, MuleSoft, SAP PI-PO]
        EDI[EDI Gateway\nX12 / EDIFACT]
    end
    subgraph Intelligence Layer
        BI[BI / Reporting\nPower BI, Tableau]
        DW[Data Warehouse\nSnowflake / Azure Synapse]
    end

    MDG <--> ERP
    ERP <--> MW
    APS <--> MW
    MW <--> WMS
    MW <--> TMS
    MW <--> EDI
    EDI <--> CUST[Customer / Restaurant\nEDI 850, 856, 810]
    EDI <--> VEND[Vendor / Supplier\nEDI 850, 855, 856]
    ERP --> DW
    WMS --> DW
    TMS --> DW
    APS --> DW
    DW --> BI
```

## Stakeholders involved

- **Solution Analysts** — set up, troubleshoot, and document how these systems work and connect.
- **IT/Integration/Middleware teams** — own the technical connections (EDI mapping, API management, middleware platforms).
- **ERP functional consultants (MM/SD/PP, etc.)** — configure core ERP modules.
- **Planning/APS administrators** — maintain forecasting and supply planning system setup.
- **WMS/DC operations teams** — configure warehouse workflows, storage rules, and labor standards inside the WMS.
- **Transportation/logistics teams** — configure routing rules, carrier rates, and load plans in the TMS.
- **BI/Analytics teams** — build and maintain dashboards and the data models behind them.
- **Business process owners** — define requirements and prioritize system improvements.
- **Vendors/software providers** — provide support, patches, and upgrade plans (SAP, Manhattan, Blue Yonder, etc.).
- **Customers/suppliers (outside trading partners)** — connect via EDI/API for order and shipment transactions.

## Inputs

- Business requirements and specs for new features or interfaces
- Master data (item, location, customer, vendor) feeding every system
- Transaction data — sales orders, purchase orders, shipment confirmations, inventory movements
- EDI transactions from trading partners (orders, shipment notices, invoices)
- System settings (pricing rules, routing rules, storage rules)
- Upgrade/patch notes from software vendors
- Incident tickets and bug reports from users

## Outputs

- Completed transactions (orders processed, shipments picked/packed/shipped, invoices created)
- Data kept in sync across systems through interfaces
- Reports and dashboards for day-to-day and executive decisions
- Audit trails and compliance records
- Specs and setup documentation
- Root cause reports for interface/system failures

## Common terminology

- **ERP (Enterprise Resource Planning)** — the main system of record for finance, procurement, sales, and core master data (SAP ECC/S4HANA, Oracle SCM Cloud/EBS).
- **APS (Advanced Planning System)** — planning software for demand forecasting, supply planning, and S&OP (Sales and Operations Planning) (o9, Kinaxis RapidResponse, Blue Yonder, SAP IBP).
- **WMS (Warehouse Management System)** — runs and improves warehouse operations: receiving, putting away, picking, packing, shipping (Manhattan Associates, Blue Yonder WMS).
- **TMS (Transportation Management System)** — plans routes, offers loads to carriers, tracks shipments, and handles freight payment (SAP TM, Oracle TMS, project44 for visibility).
- **MDG/MDM (Master Data Governance/Management)** — controls how master data is created and changed across all systems.
- **Middleware / iPaaS (Integration Platform as a Service)** — the technical layer that moves and reformats data between systems (Boomi, MuleSoft, SAP PI/PO, Azure Integration Services).
- **EDI (Electronic Data Interchange)** — standard formats for business-to-business communication (X12 in North America, EDIFACT elsewhere). Common types: 850 (purchase order), 855 (order confirmation), 856 (advance ship notice), 810 (invoice), 214 (shipment status).
- **API (Application Programming Interface)** — a modern way to connect systems directly or through a platform, increasingly replacing or working alongside batch EDI for real-time data exchange.
- **System of Record vs. System of Reference** — where data is officially kept vs. where a synced copy is used.
- **Interface / Integration** — the technical connection (batch, real-time, or near-real-time) moving data between two systems.
- **UAT (User Acceptance Testing)** — business testing of a system change before it goes live.
- **Data Warehouse / Data Lake** — a central storage place (Snowflake, Azure Synapse, Databricks) where data from multiple systems is combined for reporting and analysis.
- **Batch vs. Real-Time Integration** — whether data syncs on a schedule (e.g., nightly) or right away when something happens.

## Important KPIs

- **Interface success rate / failure rate** — % of EDI/API transactions that process without error.
- **System uptime / availability** — especially important for WMS and TMS during operating hours.
- **Batch job completion time** — whether nightly interface jobs finish before the next business day starts.
- **Data latency** — the time lag between something happening in one system and showing up correctly in another.
- **Ticket/incident volume by system** — helps show which systems or interfaces cause the most problems.
- **UAT defect rate** — number of defects found in testing per release, a sign of setup/testing quality.
- **Order-to-cash cycle time** — often slowed down by system connection delays, not the physical process itself.

## Common business decisions

- Which system is the system of record for a given piece of data when more than one system could claim it (e.g., is inventory truth the ERP or the WMS?).
- Build vs. buy vs. configure — whether a business need should be solved with existing system settings, a new interface, or custom-built software.
- Real-time API vs. batch EDI — a cost/complexity tradeoff, often decided per trading partner or how critical the process is.
- When to upgrade an old system (e.g., moving from SAP ECC to S/4HANA) and how to sequence it with other systems that depend on it.
- How much customization to allow in a WMS/TMS versus sticking with standard, out-of-the-box features (heavy customization makes future upgrades harder and riskier).
- Whether to route new connections through a shared middleware hub or allow direct system-to-system links (direct links are faster to build but become unmanageable at scale — often called "spaghetti architecture").
- Which trading partners get EDI versus a manual or portal-based ordering process, usually based on partner size and order volume.

## Real-world examples

- **An EDI 856 (advance ship notice) failure causes a DC to reject a delivery**: A supplier's shipment notice fails to send because of a mapping error after the supplier upgraded their own ERP. The DC's WMS has no record of the expected delivery, so when the truck arrives, receiving can't process it, causing a multi-hour dock delay and driver wait-time charges.
- **A batch timing mismatch causes stale inventory numbers**: The WMS updates inventory right away, but the connection to the ERP only runs every 4 hours. A planner checking available inventory in the ERP mid-shift sees stock that was already used up two hours ago, leading to an order confirmation the DC can't actually fill.
- **A system-of-record conflict during an ERP migration**: During a phased move to S/4HANA, some plants are live on the new system while others are still on the old one. A customer's pricing agreement gets updated in S/4HANA, but the connection to the old system (still serving other plants) hasn't been built yet, causing different prices depending on which plant fills the order.
- **Point-to-point integration sprawl**: Over the years, a company builds direct connections between the ERP, WMS, and a dozen trading partners. When the ERP is upgraded, a dozen connections break at once because none of them went through a shared middleware layer, and nobody has a full list of what's connected to what.
- **API replacing old EDI for real-time visibility**: A TMS connects to project44 via API to get real-time GPS shipment tracking, replacing a slower EDI status-update process, so the business can warn customers proactively when a delivery is running late.

## Enterprise systems involved

- **SAP ECC / S/4HANA** — MM (Materials Management), SD (Sales & Distribution), PP (Production Planning) modules; the ERP backbone for many large supply chain companies.
- **Oracle SCM Cloud / Oracle EBS** — an alternative ERP/SCM suite with similar coverage.
- **APS/Planning: o9 Solutions, Kinaxis RapidResponse, Blue Yonder Luminate Planning, SAP Integrated Business Planning (IBP)** — demand/supply planning and S&OP.
- **WMS: Manhattan Associates (SCALE/Active WM), Blue Yonder WMS** — warehouse execution.
- **TMS: SAP TM, Oracle Transportation Management, project44 (visibility layer)** — transportation planning, execution, and tracking.
- **MDG/MDM: SAP Master Data Governance, Informatica MDM, Reltio** — master data control and consolidation.
- **Middleware/iPaaS: Dell Boomi, MuleSoft Anypoint, SAP PI/PO, Azure Integration Services** — connecting and reformatting data.
- **EDI VAN providers/gateways** (e.g., SPS Commerce, TrueCommerce) — manage EDI routing with trading partners.
- **BI/Reporting: Power BI, Tableau** — dashboards and self-service reporting.
- **Data Warehouse/Lake: Snowflake, Azure Synapse, Databricks** — central storage feeding BI tools.

## Data flow

```mermaid
sequenceDiagram
    participant Cust as Customer (Restaurant)
    participant EDI as EDI Gateway
    participant ERP as ERP (SAP)
    participant MW as Middleware
    participant WMS as WMS
    participant TMS as TMS
    participant BI as BI/Data Warehouse

    Cust->>EDI: EDI 850 (Purchase Order)
    EDI->>MW: Transform & Validate
    MW->>ERP: Create Sales Order
    ERP->>MW: Order Confirmation
    MW->>WMS: Release Order for Picking
    WMS->>WMS: Pick / Pack / Load
    WMS->>MW: Shipment Confirmation
    MW->>TMS: Tender Load / Plan Route
    TMS->>MW: Carrier Assignment & Tracking
    MW->>EDI: EDI 856 (ASN) to Customer
    MW->>ERP: Update Order Status
    ERP->>BI: Nightly/Real-Time Data Extract
    WMS->>BI: Warehouse Performance Data
    TMS->>BI: Freight Cost & Transit Data
    BI->>Cust: (Indirect) Reporting/OTIF Visibility
```

## Common challenges

- **Old direct-connection debt** — companies that grew over time often have dozens of undocumented direct interfaces instead of a clean middleware hub, making changes risky and slow.
- **Version/upgrade mismatches** — one system upgrades before another, breaking a connection that assumed a certain data format or field length.
- **Unclear system of record** — leads to circular troubleshooting ("the WMS says the ERP is wrong, the ERP says the WMS is wrong").
- **Batch timing windows** — nightly batch jobs that don't finish in time delay the next business day's operations.
- **EDI trading partner differences** — every trading partner may set up the "same" EDI standard slightly differently, needing partner-specific mapping and testing.
- **Shadow IT / spreadsheet workarounds** — when a system doesn't do what users need, they build offline workarounds that create their own data risks.
- **Change management and testing gaps** — not enough testing before a release leads to production bugs that are far more expensive to fix after go-live.
- **Vendor roadmap dependency** — running an older version of a system (e.g., SAP ECC nearing end of support) creates urgency and risk around migration timing.

## Best practices

- Keep a current map of the systems landscape and interfaces — know what's connected to what, and how (batch vs. real-time, EDI vs. API).
- Route new connections through a middleware/iPaaS layer instead of building new direct links, to keep the setup manageable.
- Clearly document the system of record for each data type and share it so teams stop guessing.
- Build proactive interface monitoring and alerts (failed EDI transactions, stalled batch jobs) instead of waiting for a user to report missing data.
- Write specs that clearly state the source system, target system, trigger/frequency, field mappings, and error-handling steps.
- Run thorough testing with real business scenarios (not just the easy cases) before any system or interface change goes live.
- Keep version control on configuration changes and have a rollback plan for major releases.
- Involve business process owners early in interface design — technical teams often don't know the operational edge cases that matter (e.g., partial shipments, split deliveries).

## How a Solution Analyst interacts with this topic

This is core, daily work for a Solution Analyst:

- **Configuration** — setting up pricing rules, order types, or output rules in the ERP; configuring storage or wave logic in the WMS; setting up routing guides in the TMS.
- **Interface monitoring and troubleshooting** — checking EDI transaction logs for failed orders/shipment notices, tracing a "missing order" ticket back through middleware logs to find where it stalled.
- **Writing specs** — documenting exactly how a new interface or system change should behave: trigger conditions, field mappings, error handling, and who gets notified on failure.
- **Testing (UAT) coordination and execution** — writing test scripts, running test scenarios against a new release or interface, logging defects, and confirming fixes before go-live.
- **Root cause analysis** — when a transaction fails or data looks wrong in one system, tracing it back through the connected systems to find out if the issue started in master data, a batch timing gap, a mapping error, or a real system bug.
- **Cross-functional translation** — explaining to business stakeholders, in plain language, what a system limitation means for their process, and explaining to IT/developers what the business actually needs (not just what was literally asked for).
- **Release/upgrade support** — reviewing vendor release notes for ERP/WMS/TMS upgrades, checking the impact on existing setup and interfaces, and helping with testing.
- **Data reconciliation** — comparing data between systems (e.g., inventory in WMS vs. ERP) to find sync issues and their cause.

## Common interview/workplace questions

1. **"What's the difference between an ERP, a WMS, and a TMS?"** — ERP is the system of record for master data, finance, and orders. WMS runs the physical warehouse. TMS plans and manages transportation/freight. They work together, not as duplicates.
2. **"How would you troubleshoot a sales order that exists in the ERP but never showed up in the WMS?"** — Check the interface/middleware logs for that transaction, confirm the order wasn't blocked by a credit hold or missing master data, check batch job timing, and confirm the WMS didn't reject it for a data error.
3. **"What's the difference between EDI and API integration, and when would you use each?"** — EDI is a standardized, often batch-based format long used in supply chain (X12/EDIFACT). APIs are usually real-time and more flexible, but need more custom setup per partner. The choice often depends on the trading partner's capability, order volume, and need for real-time visibility.
4. **"Explain 'system of record' vs. 'system of reference' with an example."** — System of record is where data is officially created (e.g., item master in SAP ERP). System of reference is a downstream system holding a synced copy (e.g., item data in the WMS). Edits should happen in the system of record, not the copy.
5. **"A batch interface job failed overnight — walk me through your triage process."** — Check job logs for the specific error, figure out the scope (all records or just some), assess how urgent it is, determine if it's a data issue or a system/connectivity issue, tell affected stakeholders, and re-run or escalate as needed.
6. **"How do you approach writing a functional spec for a new system interface?"** — Define the source and target systems, the trigger event and frequency, exact field mappings, error-handling/retry behavior, and who gets notified on failure. Check it with both business and technical stakeholders before building it.
7. **"What are the risks of point-to-point integration versus using a middleware layer?"** — Direct connections are faster to build at first but become fragile and hard to manage at scale (one system change can break many direct links). Middleware centralizes the logic and makes the whole setup easier to maintain and troubleshoot.
8. **"How do you validate a system change during UAT?"** — Build test scripts covering both normal and edge-case scenarios (partial shipments, credit holds, backorders), run them in a test environment that mirrors production, log and prioritize defects, and get formal business sign-off before go-live.

## Summary

The enterprise systems landscape is the environment every supply chain process runs inside: ERP as the backbone system of record, APS for planning, WMS for warehouse execution, TMS for transportation, and BI for reporting, all connected through EDI, APIs, and middleware. Solution Analysts work at the meeting point of these systems: configuring them, watching the interfaces between them, writing the specs that define how they should behave, and fixing the cases where two systems disagree. Knowing which system owns which data, and how data actually moves between them, is the most practical skill for solving real-world supply chain system problems.

## Related Topics

- [Master Data](16-Master-Data.md)
- [Supply Chain KPIs](18-Supply-Chain-KPIs.md)
- [Warehouse Operations](09-Warehouse-Operations.md)
- [Transportation](10-Transportation.md)
- [Solution Analyst Handbook](19-Solution-Analyst-Handbook.md)
- [Enterprise Business Processes](15-Enterprise-Business-Processes.md)
