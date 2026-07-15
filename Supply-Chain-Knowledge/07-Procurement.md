# Procurement

## Overview

Procurement is how a business actually gets the goods and services it needs. It covers negotiating with suppliers, issuing purchase orders (POs — formal order documents), managing contracts, and holding suppliers accountable for cost, quality, and delivery. Where replenishment decides "we need 40,000 cases of patties by Thursday," procurement makes sure there's a supplier under contract, at an agreed price, who can actually deliver those 40,000 cases — and who will still be a reliable partner next quarter, next year, and through the next supply problem.

In a HAVI-style operation supporting a fast-food chain like McDonald's, procurement works at two different levels. **Strategic sourcing** is the long-term work — running an RFP (Request for Proposal — a formal bid process) for a new beef supplier, negotiating a three-year packaging contract, or building a backup-supplier plan for a critical ingredient. **Tactical purchasing** is the daily execution — turning a replenishment need into a purchase order, chasing a late shipment, fixing an invoice mismatch. Both matter, and a Solution Analyst usually touches both, though the systems and skills differ.

## Why this matters

Procurement decisions shape the cost, risk, and resilience of the whole supply chain. A poorly negotiated contract or too much reliance on one supplier doesn't cause problems right away — it shows up six months later when that supplier has a quality issue, a price spike, or can't keep up with demand, and there's no backup plan. In food service, procurement also carries food safety and brand risk. A supplier failing an audit isn't just a cost problem — it can lead to a recall and damage the restaurant brand's reputation.

HAVI-style distributors often buy on behalf of, or in close coordination with, the restaurant brand's corporate supply chain team. So procurement here isn't just about cutting costs — it's a trust relationship where the distributor is expected to protect quality and keep supply flowing, not just chase the lowest price.

## Business problem being solved

Procurement solves: how do we buy the right goods, from the right suppliers, at the right cost, with the right level of risk, and keep that relationship healthy over time? Specifically:

- Which suppliers can meet our volume, quality, and food-safety needs?
- How do we get good pricing without risking supply continuity?
- How do we structure contracts to protect against price swings (like beef or wheat prices moving with the market), while still being attractive enough for suppliers to want the business?
- How do we turn planning needs into purchase orders efficiently, without redoing work by hand?
- How do we spot a supplier's performance slipping before it becomes a crisis?

## Business objectives

- Secure reliable, compliant supply at a good total cost (not just unit price — also freight, quality risk, and payment terms)
- Reduce reliance on a single supplier for critical ingredients/packaging
- Keep supplier quality and food-safety compliance high (critical in fast food/cold chain)
- Make the purchase-to-order process smooth so daily buying doesn't become a bottleneck
- Build supplier scorecards (performance report cards) and reviews that catch problems early
- Support the business's sustainability and diversity sourcing goals where they apply
- Negotiate contract terms that give cost predictability against volatile commodity markets

## Where this fits in the end-to-end supply chain

```mermaid
flowchart LR
    A[Demand Planning] --> B[Supply Planning]
    B --> C[Inventory Management]
    C --> D[Replenishment]
    D --> E[Procurement]
    E --> F{Sourcing Type}
    F -->|Strategic| G[RFQ/RFP, Contract Negotiation]
    F -->|Tactical| H[PO Creation & Release]
    G --> I[Supplier Contract]
    H --> J[Supplier Fulfillment]
    I --> J
    J --> K[Receiving / Warehouse Operations]
    K --> L[Distribution to Restaurants]
```

Procurement is the bridge between "the plan says we need this" (replenishment) and "a supplier actually ships it" (execution). Strategic sourcing happens well ahead of need (months to years). Tactical purchasing happens continuously, as replenishment needs come up.

## Stakeholders involved

- **Category Managers / Strategic Sourcing Managers** — own supplier relationships and long-term contracts for a category (proteins, produce, packaging, etc.)
- **Buyers / Tactical Purchasing Analysts** — handle day-to-day PO creation, order tracking, and issue fixing
- **Suppliers** — the companies being sourced, negotiated with, and measured
- **Quality Assurance / Food Safety** — audits and approves suppliers, sets compliance rules
- **Legal** — reviews and negotiates contract terms, liability, and indemnity clauses
- **Finance / Accounts Payable** — manages payment terms, invoice matching, and cost accounting
- **The Customer's Corporate Supply Chain Team (e.g., McDonald's)** — often has approval rights over key suppliers, sets specs, and may co-run sourcing events for system-wide ingredients
- **Inventory & Replenishment Planners** — create the demand signals that tactical procurement turns into orders
- **Solution Analysts / IT** — set up procurement systems, maintain supplier and material data, build reports

## Inputs

- Replenishment requirements / purchase requests
- Supplier catalogs, price lists, and contract terms
- RFQ/RFP responses and supplier bids
- Supplier quality/audit scores and compliance certifications
- Commodity market pricing (e.g., beef, wheat, cooking oil)
- Contract terms (pricing, volume commitments, payment terms, service levels)
- Specifications from the restaurant brand (product specs, packaging specs, food safety standards)

## Outputs

- Signed supplier contracts / master agreements
- Purchase orders (POs)
- Supplier scorecards and performance reports
- Approved supplier list (by category/material)
- Cost savings and negotiation reports
- Contract compliance and spend-under-management reports (spend-under-management is explained below)

## Common terminology

- **Strategic sourcing** — the structured, long-term process of picking and contracting suppliers for a category, often involving formal bid events and multi-year agreements
- **Tactical/transactional purchasing** — routine, ongoing order placement against existing contracts/catalogs
- **RFI / RFQ / RFP** — Request for Information / Request for Quote / Request for Proposal, each a more formal step in asking suppliers to bid
- **Direct procurement** — buying materials that go directly into the product sold (e.g., beef, buns, packaging that touches food)
- **Indirect procurement** — buying goods/services that support the business but aren't part of the product (e.g., maintenance supplies, office equipment, trucks, software)
- **Purchase Order (PO)** — a formal, legally binding order stating item, quantity, price, and delivery terms
- **Blanket PO / Contract PO** — a standing agreement covering multiple orders over time against a pre-set price/volume
- **Spend under management** — the percent of total company spend that goes through formal, approved procurement processes (versus off-contract spend)
- **Supplier scorecard** — a regular performance report covering quality, delivery, cost, and compliance
- **Second sourcing / dual sourcing** — deliberately using more than one supplier for a critical item, to reduce the risk of relying on just one
- **Total Cost of Ownership (TCO)** — judging supplier cost beyond just unit price, including freight, quality risk, payment terms, and the cost of switching suppliers
- **Procure-to-Pay (P2P)** — the full process from request through PO, receiving, invoice, and payment (covered in more depth in Enterprise Business Processes)
- **Maverick spend** — purchases made outside approved contracts/processes, usually at worse pricing and less oversight

## Important KPIs

- **Cost savings / cost avoidance %** — savings from negotiations compared to the old/prior pricing
- **Spend under management %** — share of total spend going through approved procurement channels
- **Supplier on-time delivery %** — a key input to the supplier scorecard
- **PO cycle time** — time from request/need to PO issuance
- **Supplier quality/defect rate** — rejected shipments, quality holds, audit findings
- **Contract compliance rate** — purchases made at contracted terms versus off-contract
- **Single-source risk exposure** — percent of critical spend with only one qualified supplier
- **Supplier scorecard composite score** — a blended quality/delivery/cost/compliance rating

## Common business decisions

- Single-source vs. dual-source a critical ingredient — the cost savings of using one supplier versus the safety of splitting the business across two
- Fixed-price vs. index-linked contract for commodity-exposed ingredients (e.g., beef priced against a USDA index) — protects against price swings but shifts risk between the two sides
- Whether to bring on a new, cheaper supplier or stay with an existing one with a strong quality/reliability record
- How to set payment terms (net 30 vs. net 60) balancing the supplier's cash flow needs against the company's own cash position
- When a supplier underperforms on the scorecard, whether to start a corrective action plan, cut their share of orders, or end the relationship
- How much volume to commit to by contract (locking in price/capacity) versus staying flexible for spot buying
- Whether packaging/indirect categories should be centralized under strategic sourcing or left to local/tactical buyers

## Real-world examples

**RFP for a new bun supplier.** A distributor needs a second bun supplier to reduce reliance on a single bakery. Category management issues an RFP listing volume needs, food-safety certifications (like SQF/BRC), spec requirements (weight, size, shelf life), and pricing structure. Responses are scored on a weighted scale (price 40%, quality/compliance 30%, capacity/reliability 20%, sustainability 10%). The winning supplier then goes through a qualification/audit process before the first PO is issued.

**Commodity-indexed beef contract.** Beef pricing swings a lot. A supply contract might tie the price to a published USDA beef index plus a fixed processing fee, so both sides share the risk instead of the distributor absorbing a price spike or the supplier absorbing a crash. Procurement analysts track the index and check invoiced pricing against the contract formula every month.

**Tactical PO issuance from replenishment.** A local DC's replenishment system creates a need for 500 cases of frozen fries. Since this SKU runs under an existing blanket contract with a pre-set price and terms, the system auto-generates and releases a PO with no buyer needed. This is the "straight-through processing" that tactical purchasing aims for with stable, contracted categories.

**Supplier scorecard triggers a corrective action.** A packaging supplier's on-time delivery drops from 98% to 89% over two quarters, and a quality audit finds more damaged-carton complaints. The scorecard flags this, triggering a formal corrective action meeting. The category manager and supplier agree on the root cause (a new production line ramping up issues) and set a fix-it timeline, with a checkpoint before any orders shift to another supplier.

**Emergency sourcing during a supply disruption.** A freeze hits a produce supplier's region, wiping out lettuce supply. Procurement has to quickly qualify a backup regional supplier under emergency terms (a faster quality check, temporary pricing) to keep restaurants supplied, accepting a higher short-term cost in exchange for keeping supply flowing.

```mermaid
sequenceDiagram
    participant Cat as Category Manager
    participant Sup as Prospective Suppliers
    participant QA as Quality/Food Safety
    participant Buyer as Tactical Buyer
    participant ERP as SAP/Coupa/Ariba

    Cat->>Sup: Issue RFP (specs, volume, terms)
    Sup->>Cat: Submit bids/proposals
    Cat->>Cat: Score bids (cost, quality, capacity)
    Cat->>QA: Request supplier audit/certification
    QA->>Cat: Audit result (pass/fail/conditional)
    Cat->>Sup: Award contract, negotiate final terms
    Cat->>ERP: Create contract / source list / price agreement
    Note over Buyer,ERP: Ongoing tactical cycle
    Buyer->>ERP: Requisition from replenishment demand
    ERP->>Sup: PO issued against contract
    Sup->>ERP: ASN / shipment confirmation
    ERP->>Buyer: Goods receipt & invoice matching
```

## Enterprise systems involved

- **SAP ECC/S4HANA (MM module)** — purchase requests, purchase orders, vendor records, contract management
- **SAP Ariba** — strategic sourcing, bid events, supplier management, contract lifecycle management
- **Coupa** — a procure-to-pay platform for requisitions, spend visibility, and supplier catalogs (common in indirect procurement)
- **Oracle Procurement Cloud** — another ERP-based sourcing and purchasing suite
- **Blue Yonder / o9 / Kinaxis** — feed demand/replenishment needs that drive tactical purchase volumes
- **Anaplan** — spend planning, budget vs. actual procurement cost modeling
- **EDI (850 Purchase Order, 855 PO Acknowledgment, 810 Invoice)** — standard electronic transactions between buyer and supplier systems
- **Power BI / Tableau** — supplier scorecards, spend analytics, contract compliance dashboards

## Data flow

```mermaid
flowchart LR
    A[Replenishment Requirement] --> B[Purchase Requisition]
    C[Contract / Price Agreement<br/>from Strategic Sourcing] --> B
    B --> D[Purchase Order]
    D --> E[Supplier: ASN / Shipment]
    E --> F[Receiving / WMS Goods Receipt]
    F --> G[Invoice Matching<br/>PO vs Receipt vs Invoice]
    G --> H[Accounts Payable / Payment]
    F --> I[Supplier Scorecard Update]
    I --> C
```

## Common challenges

- **Commodity price volatility** — proteins, grains, and oils can swing 20-30%+ in a year, and contracts have to balance predictability against staying competitive
- **Single-source dependency risk** — cheaper to put all your volume with one supplier, riskier if that supplier has a problem; this tension never fully goes away, it just gets managed
- **Maverick spend / off-contract buying** — local buyers going around negotiated contracts for convenience, which erodes savings and compliance
- **Long qualification timelines for food-safety-sensitive categories** — a new protein supplier might take 6-12 months to audit, certify, and ramp up, which doesn't help during an urgent shortage
- **Master data misalignment** — vendor or price data in the system not matching what was actually negotiated, causing PO price mismatches and invoice disputes
- **Balancing corporate customer requirements with distributor economics** — when the customer (e.g., McDonald's corporate) requires a specific approved supplier list, the distributor has less room to negotiate on price
- **Contract compliance tracking** — making sure purchases actually happen at negotiated contract terms, instead of defaulting to old habits or a convenient off-contract vendor
- **Supplier performance data lag** — scorecards built on quarterly data can miss a new problem for months

## Best practices

- Build and maintain a backup-supplier plan for any ingredient/packaging item that's critical (high volume, high brand impact, few suppliers available)
- Use total cost of ownership (TCO), not just unit price, when judging supplier bids — freight, quality risk, and payment terms all matter
- Keep supplier scorecards active and reviewed on a regular schedule (monthly/quarterly), not just at contract renewal
- Move routine, stable-demand categories toward blanket contracts and automatic PO release, to free up buyers for exception handling
- Bring in quality/food safety early in supplier qualification — don't lock in a sourcing decision financially before compliance signs off
- Keep vendor and price-agreement data clean in the system; most PO/invoice disputes trace back to a data mismatch, not a real pricing disagreement
- Build contracts (index-linked pricing, volume tiers) that share risk sensibly between buyer and supplier, instead of pushing all the risk one way
- Track spend-under-management and maverick spend directly — it's a good sign of how well procurement rules are actually being followed

## How a Solution Analyst interacts with this topic

- **Vendor and material master data setup** — configuring supplier records, price agreements, and source lists in SAP/Ariba/Coupa so tactical POs generate correctly
- **Requirements gathering for sourcing events** — helping category managers turn business needs (volume, specs, service levels) into structured RFQ/RFP templates in the sourcing tool
- **PO/invoice discrepancy troubleshooting** — figuring out why an invoice doesn't match the PO or goods receipt (a classic three-way match failure), tracing it to a price agreement error, quantity issue, or timing problem
- **Building supplier scorecards and spend dashboards** — pulling delivery, quality, and cost data into Power BI/Tableau reports that category managers and buyers actually use
- **System integration for EDI transactions** — mapping and testing PO (850), PO acknowledgment (855), and invoice (810) transaction flows with new suppliers
- **UAT for procurement system changes** — testing new contract pricing rules, approval workflows, or catalog updates before go-live in Ariba/Coupa/SAP
- **Process documentation** — writing functional specs and step-by-step guides for how replenishment needs flow into procurement, especially where system logic (auto-PO vs. manual review thresholds) needs clear rules
- **Cross-functional coordination** — sitting between replenishment/inventory teams (who create demand) and category managers (who own supplier relationships) to make sure system-generated needs match real supplier capacity and terms

## Common interview/workplace questions

1. **"What's the difference between strategic sourcing and tactical purchasing?"** — Strategic sourcing is the longer-term process of picking and negotiating suppliers and contracts (bid events, multi-year deals). Tactical purchasing is the ongoing, day-to-day execution of orders against those existing agreements.
2. **"How would you evaluate competing supplier bids beyond just price?"** — Use total cost of ownership: freight, quality/defect risk, payment terms, capacity/reliability, and certifications, usually through a weighted scoring matrix.
3. **"Why would a company deliberately use two suppliers for the same item instead of consolidating for better pricing?"** — Risk management. Single-sourcing is cheaper but risks a total supply loss if that one supplier has a problem, which is unacceptable for brand-critical menu items.
4. **"An invoice doesn't match the purchase order. How do you troubleshoot?"** — Check the three-way match (PO, goods receipt, invoice) for quantity/price mismatches, verify the price agreement/contract terms in the vendor record, and check for timing issues (partial shipments, mid-contract price changes).
5. **"How would you structure a contract to manage commodity price volatility (e.g., beef)?"** — Index-linked pricing tied to a published market index plus a fixed processing fee, so both sides share the risk instead of one side absorbing all the swings.
6. **"What is 'maverick spend' and why does it matter?"** — Purchases made outside approved contracts/processes. It erodes negotiated savings, weakens compliance/quality checks, and reduces the company's overall spend visibility and negotiating power.
7. **"How do you decide if a supplier's performance issue warrants termination vs. a corrective action plan?"** — It depends on severity/pattern (one-off vs. repeated), root cause (a fixable operational issue vs. a real capability gap), how critical the item is, and whether a qualified backup supplier is available.
8. **"What role does food safety/quality play in supplier selection for a restaurant supply chain, and how does it differ from a typical industrial procurement process?"** — Food safety certification (SQF, BRC, HACCP compliance) is often a hard requirement before commercial talks even start, unlike many industrial categories where it's just one factor among several. A supplier can have the best price and still be disqualified outright for failing a food safety audit.

## Summary

Procurement is where supply chain planning meets real-world business — negotiating and contracting with suppliers (strategic sourcing) and executing the resulting purchase orders day to day (tactical purchasing). In a fast-food/cold-chain distribution environment, procurement carries extra weight because supplier failures aren't just cost problems, they're brand and food-safety risks. A Solution Analyst's role covers both sides: setting up the systems that make daily buying efficient (vendor master data, price agreements, auto-PO logic), and supporting the strategic side with clean data, scorecards, and documentation that help category managers make good sourcing decisions.

## Related Topics

- [Replenishment](06-Replenishment.md)
- [Inventory Management](05-Inventory-Management.md)
- [Supply Planning](04-Supply-Planning.md)
- [Enterprise Business Processes](15-Enterprise-Business-Processes.md)
- [Master Data](16-Master-Data.md)
- [Enterprise Systems](17-Enterprise-Systems.md)
- [Supply Chain KPIs](18-Supply-Chain-KPIs.md)
