# Master Data

## Overview

Master data is the set of core records that every transaction in a supply chain system depends on. This includes items/materials, locations (plants, DCs, storage bins), customers, vendors/suppliers, bills of material (BOMs), and pricing rules. It's called "master" data because it doesn't change every day like a sales order or purchase order does. But when it's wrong, everything built on top of it is wrong too — often without anyone noticing right away.

If you're new to a Solution Analyst role, learn this fast: master data is boring until the day it isn't. Nobody notices good master data. Everybody notices bad master data, usually at the worst time. A truck can't be loaded because a pallet field was never filled in. An invoice doesn't match a purchase order because of a unit mismatch. A new menu item can't be ordered by 3,000 restaurants because its record is stuck waiting for approval.

In a HAVI-style setup supporting a QSR (quick-service restaurant) chain like McDonald's, master data isn't just an IT concern. It's the foundation the whole distribution network runs on. Every DC's warehouse system, every carrier's routing guide, every restaurant's ordering app, every forecast, and every invoice check reads from the same item, location, customer, and vendor records (or from copies that are supposed to match them).

## Why this matters

Master data errors cost more than they look like because they repeat. A wrong price on one order is a one-time problem. A wrong price rule in the master data can quietly charge the wrong price on every order for that customer and item, until someone catches it — maybe a month later, after thousands of orders already went out.

Solution Analysts work in the master data details every day: reviewing change requests, checking field values, running data quality reports, and building the approval steps meant to stop bad data before it reaches production systems. If you don't know master data structures well, you can't fix most of the "why did this order fail" tickets that land on your desk.

## Business problem being solved

Without careful master data management, companies end up with:

- **Duplicate and conflicting records** — the same vendor entered three times with three slightly different addresses, so the company can't combine spend to negotiate better discounts.
- **Different definitions across systems** — the ERP (Enterprise Resource Planning — the main business system) says a case of burger buns is 8 packs of 12. The WMS (Warehouse Management System) thinks it's 6 packs of 16, because someone typed the conversion wrong during setup. Now every pallet count, truck space calculation, and inventory count is off.
- **Slow, error-prone new item setup** — a new limited-time sandwich can't launch on schedule because nobody realized the item record, BOM, and customer pricing all had to be created and approved, in order, across three systems before the DC could even get the first shipment.
- **Broken automation** — EDI (Electronic Data Interchange — the standard way businesses send orders and invoices to each other electronically) transactions, auto-replenishment, and demand planning all assume clean, complete master data. Bad data in the item record becomes a bad forecast, a bad purchase order, and a bad invoice.

Master data management (MDM) exists to make sure there's one trusted, well-controlled answer to "what is this item, where does it live, who sells it to whom, and at what price" — and that every other system uses that same answer.

## Business objectives

- Set up one clear, trusted source (or a clearly assigned system of record) for each type of master data.
- Let the business add new items, locations, customers, and vendors quickly and safely, without losing data quality.
- Stop order blocks, invoice mismatches, and shipment errors caused by missing or wrong master records.
- Support accurate automated planning. Forecasts, replenishment, and truck-load plans all depend on correct case pack, pallet, and lead time data.
- Provide an audit trail and meet compliance rules (especially for food safety, allergen data, and financial controls like requiring two people to approve vendor banking changes).
- Cut down on manual rework caused by data errors found late instead of caught early.

## Where this fits in the end-to-end supply chain

Master data isn't one stage in the supply chain. It's the foundation under every stage. Demand planning needs item and location data to build forecasts by SKU (Stock Keeping Unit — a unique item code) and DC. Supply planning and procurement need vendor and BOM data to create purchase orders. Manufacturing needs BOMs and routing data. Warehouse teams need item details (size, weight, pallet setup) to plan storage and labor. Transportation needs location data (addresses, delivery windows) to build routes. Finance needs pricing and customer data to bill correctly.

```mermaid
erDiagram
    ITEM_MATERIAL ||--o{ BOM_COMPONENT : "used in"
    ITEM_MATERIAL ||--o{ PRICING_CONDITION : "priced by"
    ITEM_MATERIAL ||--o{ UOM_CONVERSION : "has"
    ITEM_MATERIAL }o--|| ITEM_CATEGORY : "classified as"
    LOCATION ||--o{ ITEM_MATERIAL : "stocks (plant/DC data)"
    LOCATION ||--o{ INVENTORY_BALANCE : "holds"
    CUSTOMER ||--o{ PRICING_CONDITION : "receives"
    CUSTOMER ||--o{ SALES_ORDER : "places"
    CUSTOMER }o--|| LOCATION : "ship-to / sold-to"
    VENDOR ||--o{ PURCHASE_ORDER : "fulfills"
    VENDOR ||--o{ ITEM_MATERIAL : "supplies (source list)"
    VENDOR }o--|| LOCATION : "ships from"
    BOM_COMPONENT }o--|| ITEM_MATERIAL : "references component"
    SALES_ORDER ||--o{ ITEM_MATERIAL : "line item"
    PURCHASE_ORDER ||--o{ ITEM_MATERIAL : "line item"

    ITEM_MATERIAL {
        string material_number PK
        string description
        string base_uom
        string material_type
        decimal case_pack_qty
        decimal pallet_tie
        decimal pallet_high
        string plant_status
    }
    LOCATION {
        string location_code PK
        string location_type
        string address
        string timezone
        string dc_region
    }
    CUSTOMER {
        string customer_number PK
        string customer_name
        string sold_to_address
        string ship_to_address
        string price_group
    }
    VENDOR {
        string vendor_number PK
        string vendor_name
        string vendor_address
        string payment_terms
        string incoterms
    }
    BOM_COMPONENT {
        string bom_id PK
        string parent_material FK
        string component_material FK
        decimal quantity
        string uom
    }
    PRICING_CONDITION {
        string condition_record_id PK
        string customer_number FK
        string material_number FK
        decimal price
        date valid_from
        date valid_to
    }
```

## Stakeholders involved

- **Master Data Governance team / Data Stewards** — own the approval steps and rules for each data field.
- **Solution Analysts** — set up master data structures, check change requests, fix data-driven order failures.
- **Category/Procurement teams** — request new vendor and item records, own vendor relationship data.
- **Demand/Supply Planners** — use item and location data; flag data problems that break forecasts.
- **Warehouse Operations** — depend on correct item size, weight, and pallet setup data.
- **Finance/Pricing teams** — own pricing records and check customer billing data.
- **IT/Integration teams** — maintain the technical connections (interfaces, MDM tools) that copy master data across systems.
- **Client/Customer stakeholders** (e.g., the QSR chain's own supply chain team) — often help define item specs, especially for their own branded items.
- **Quality/Food Safety** — own allergen, shelf-life, and spec data attached to item records.

## Inputs

- New item requests (from marketing/menu teams, e.g., a new limited-time item)
- New vendor onboarding forms (from procurement, including tax and banking details)
- New customer/location setup requests (e.g., a new restaurant opening, a new DC)
- Engineering/spec changes (BOM updates, recipe changes)
- Contracts and pricing agreements (from category management/finance)
- Data quality audit findings that need fixing
- System migration/merge projects (e.g., moving to a new ERP) needing bulk data conversion

## Outputs

- Approved master records ready to use (in ERP, WMS, TMS, planning systems)
- Unit conversion tables for accurate case/pallet/truck calculations
- Pricing records that drive order and invoice pricing
- BOMs that support production planning
- Data quality reports and audit trails
- Change history logs for compliance (financial rules, food safety tracing)

## Common terminology

- **Item Master / Material Master** — the record describing a SKU: description, unit of measure, weight, size, case pack, pallet setup, shelf life, and type (finished good, raw material, packaging).
- **Location Master / Plant Master** — plants, DCs, storage locations, including address, time zone, hours, and role.
- **Customer Master** — sold-to, ship-to, bill-to, payer records; may be layered (a restaurant chain's HQ as sold-to, individual restaurants as ship-to).
- **Vendor/Supplier Master** — vendor ID, address, payment terms, shipping terms, banking details, and which items they supply.
- **BOM (Bill of Materials)** — the recipe or structure showing what parts make up a finished item (e.g., a burger BOM listing bun, patty, cheese, and wrapper with quantities).
- **UOM (Unit of Measure) Conversion** — the ratio between a single unit (each), a case, and a pallet. This matters for order sizes, truck space, and inventory counts.
- **Pallet Tie/High** — how many cases fit per layer (tie) and how many layers fit per pallet (high). This drives truck loading and warehouse storage plans.
- **Pricing Condition Record** — the record linking a customer and item (sometimes with a date range) to a specific price, discount, or fee.
- **Source List** — the approved vendor(s) for a given item at a given plant, sometimes with priority or split ratios.
- **MDG (Master Data Governance)** — SAP's tool for controlling how master data gets created and changed.
- **Golden Record** — the one, checked, trusted version of a master data record.
- **Data Steward** — the person responsible for the quality of one type of master data.

## Important KPIs

KPIs (Key Performance Indicators) are the numbers used to measure how well something is working.

- **Master data accuracy rate** — % of records that pass validation rules (e.g., required fields filled in, unit conversions consistent).
- **Time-to-create** — how long it takes from a new item/vendor request to an approved, usable record.
- **Duplicate record rate** — % of records found to be duplicates during regular cleanup.
- **First-pass approval rate** — % of change requests approved without being sent back for fixes.
- **Data completeness %** — percentage of required fields filled in across all item records.
- **Downstream error rate from master data** — order blocks, invoice mismatches, or shipment errors traced back to a master data cause.
- **Item master change lead time** — how long it takes a price or spec change to reach every system that uses it.

## Common business decisions

- Who owns the "system of record" for each type of data when more than one system touches it (e.g., is pricing owned by the ERP or a separate pricing tool)?
- What approval level is needed for vendor banking changes (a common area for fraud)?
- How strictly to standardize item names across a merged or acquired business.
- Whether to allow local or regional versions of global master data templates (e.g., a country-specific tax code).
- When to retire or block old items versus keeping them for historical reports.
- How to handle "rush" new item requests (e.g., a limited-time item with only 6 weeks' notice) without skipping needed checks.
- Whether a customer-specific price beats a standard price list, and how to resolve conflicts.

## Real-world examples

- **A new item breaks truck load planning**: A new limited-time burger item goes live. The item record is set up with a case pack of 12, but the pallet tie/high fields are left at the system default (10 tie x 5 high) instead of the correct 8x6 for this taller box. Weeks later, DCs report trucks arriving with wasted space, and pallets that don't stack right, causing damaged product. The cause: nobody checked the box size against the pallet setup before launch.
- **A unit mismatch causes fake shortages**: The ERP shows a syrup item's case pack as "6 each per case," but the WMS was set up with "12 each per case" during an old system conversion. Every replenishment order the WMS creates is now off by 2x, causing repeated "short pick" problems at the DC and emergency deliveries to restaurants.
- **Vendor duplication hides savings**: Procurement finds, during a spend review, that the same paper cup supplier exists as three separate vendor records (different plants set them up on their own over the years) — hiding the fact that combined volume should get a better discount.
- **An expired price causes billing disputes**: A promotional price record was set up with an end date that passed mid-month, but the promotion was extended verbally without updating the system. Orders placed after the expiry billed at full price, causing a wave of customer complaints and refunds.

## Enterprise systems involved

- **SAP ECC / S/4HANA** — Materials Management (MM) for item and vendor data, Sales & Distribution (SD) for customer data and pricing, Production Planning (PP) for BOMs.
- **SAP MDG (Master Data Governance)** — manages approval steps for creating or changing material, vendor, and customer data.
- **Oracle SCM Cloud / Oracle EBS** — similar item, supplier, and customer modules for Oracle-based setups.
- **Informatica MDM / Reltio / other MDM tools** — combine master data across systems, matching records and deciding which one "wins" when they conflict.
- **Manhattan Associates WMS / Blue Yonder WMS** — use item data (size, pallet setup) for storage and picking; often keep their own extra item tables.
- **Planning systems (o9, Kinaxis, Blue Yonder, SAP IBP)** — use item and location data for forecasting and supply planning.
- **Power BI / Tableau** — data quality dashboards, completeness scores, duplicate detection reports.
- **EDI / middleware (Boomi, MuleSoft, SAP PI/PO)** — copy master data changes across systems, either right away or in scheduled batches.

## Data flow

```mermaid
flowchart LR
    A[New Item / Vendor / Customer Request] --> B[Data Steward Review]
    B --> C{Governance Workflow\nMDG / Approval Queue}
    C -->|Rejected| D[Return for Correction]
    D --> B
    C -->|Approved| E[System of Record\nSAP ERP / Oracle SCM]
    E --> F[Middleware / EDI / API Sync]
    F --> G[WMS\nManhattan / Blue Yonder]
    F --> H[TMS\nSAP TM / Oracle]
    F --> I[Planning System\no9 / Kinaxis / IBP]
    F --> J[BI / Reporting Layer\nPower BI / Snowflake]
    G --> K[Warehouse Transactions]
    H --> L[Shipment Planning]
    I --> M[Forecast & Replenishment]
    J --> N[Executive & Ops Dashboards]
```

## Common challenges

- **No clear system of record** — when three systems each think they "own" pricing, updates conflict and cause chaos.
- **Approval steps too slow for the business** — a 3-week new-item approval process doesn't work when marketing needs a limited-time item live in 4 weeks. Analysts constantly balance control against speed.
- **Old data problems** — decades of manual entry, mergers, and system moves leave thousands of duplicate or incomplete records nobody has time to clean up.
- **Unclear field meaning** — "case pack" might mean different things to different teams (inner pack vs. shipping case), causing silent setup mistakes.
- **Local exceptions drifting from global standards** — a plant-level fix for one problem quietly becomes a permanent, undocumented difference.
- **Allergen/food safety data gaps** — missing or outdated spec data on food items creates real safety risk, not just inconvenience.
- **Slow updates reaching all systems** — a price fix made in the ERP doesn't reach the DC's WMS or the customer ordering app until the next nightly batch, causing a window of wrong pricing.

## Best practices

- Build field-level checks into the creation process itself — not just "is it filled in" but "does this value make sense for this item type."
- Set and communicate one clear "system of record" per data type, so nobody is confused about which system to trust.
- Require warehouse teams to sign off on size/pallet data before a new item ships, not after the first truck fails to load.
- Run regular duplicate-detection and completeness checks instead of waiting for a failure to reveal the problem.
- Keep a change log for every master record, especially vendor banking details and pricing — a common target for both fraud and compliance review.
- Create a faster (but still controlled) path for urgent item launches, with a clear minimum set of required data.
- Write down team habits and conventions (e.g., "this plant always uses X format") so setup doesn't depend on one person's memory.

## How a Solution Analyst interacts with this topic

This is where the job gets hands-on. On a given day, a Solution Analyst might:

- Review a new item request and check that unit of measure, case pack, pallet tie/high, weight, and shelf life are all filled in and make sense together (e.g., case weight should roughly match each-weight times case pack — a mismatch is a warning sign).
- Set up or fix unit conversion chains (each to inner pack to case to pallet) and confirm they match between the ERP and the WMS.
- Investigate a ticket where a DC reports "system shows wrong case quantity" — tracing whether the problem started in the ERP, in old WMS item data, or in an EDI message that didn't update.
- Write or update a spec for a vendor master change request, defining who must approve it (e.g., a banking detail change needing finance sign-off to prevent fraud).
- Build or maintain a data quality dashboard (often in Power BI) showing percent complete, duplicate counts, and how long change requests have been open.
- Support new customer/location setup — for example, setting up a new restaurant's ship-to record with the right delivery windows, dock constraints, and price group.
- Take part in data cleanup projects, e.g., before an ERP migration, running duplicate checks and fixing conflicting vendor addresses.
- Work with category/procurement teams to confirm a new vendor's approved item list and shipping terms are set up right so purchase orders route correctly.
- Review BOM changes for a recipe update and confirm the quantities and units are correct to avoid production planning errors.

## Common interview/workplace questions

1. **"What's the difference between a system of record and a system of reference for master data?"** — The system of record is where the data is created and officially kept (e.g., the ERP). The system of reference is a downstream system using a synced copy (e.g., the WMS). Mixing these up leads to people editing the wrong system.
2. **"A new item was created but the DC says it can't build a full pallet — what would you check first?"** — Check the case pack and pallet tie/high fields against the item's real dimensions, and confirm the unit conversion matches between the ERP and WMS.
3. **"How would you handle a request to skip data governance to rush a new item live?"** — Suggest a faster path with a minimum required data set (not zero checks), and track any remaining gaps as follow-up items instead of silently skipping validation.
4. **"What causes duplicate vendor or customer records, and how do you prevent them?"** — Different teams creating records without checking for existing ones first. Prevent it with a required search-before-create step in the approval process.
5. **"Explain how a pricing condition record works and what happens if it expires unnoticed."** — It's a rule linking a customer and item (and sometimes a date range) to a price. If the end date passes without renewal, orders fall back to the base price, which can cause billing disputes if a promotion was verbally extended but never updated in the system.
6. **"What's a BOM and why does it matter outside of manufacturing?"** — It's the defined list of parts that make up an item. Even in distribution, it matters for kitting, co-pack items, and understanding substitutions or allergen exposure.
7. **"How do you decide what data should be governed globally versus allowed as a local override?"** — Weigh the need for consistency (reporting, comparing across plants) against real local needs (tax, regulation, operations). Document any override with a reason and an owner.
8. **"Walk me through what happens end-to-end when a new vendor is onboarded."** — Procurement submits a request with tax/banking info. A data steward checks it and looks for duplicates. It goes through approval (often multiple levels for banking data). The vendor record is published in the ERP. Approved items and pricing get linked. The record then syncs to other systems through middleware/EDI.

## Summary

Master data is the invisible foundation every supply chain transaction depends on. Item, location, customer, vendor, BOM, and pricing records have to be accurate, complete, and in sync across every system that uses them. One bad field — a wrong pallet setup, a stale price, a duplicate vendor — doesn't just cause one error. It quietly breaks every transaction built on top of it, often discovered later and at a cost. Solution Analysts are the practical guardians of this data: checking change requests, tracing failures back to their cause, and building the guardrails that let the business move fast without breaking things.

## Related Topics

- [Enterprise Systems](17-Enterprise-Systems.md)
- [Supply Chain KPIs](18-Supply-Chain-KPIs.md)
- [Procurement](07-Procurement.md)
- [Warehouse Operations](09-Warehouse-Operations.md)
- [Solution Analyst Handbook](19-Solution-Analyst-Handbook.md)
- [Supply Chain Glossary](21-Supply-Chain-Glossary.md)
