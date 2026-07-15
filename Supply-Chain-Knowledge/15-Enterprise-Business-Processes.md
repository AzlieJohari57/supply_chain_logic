# Enterprise Business Processes

## Overview

Every supply chain conversation eventually runs into a few big processes that cut across all departments and systems: **Order-to-Cash (O2C — everything from a customer placing an order to the company getting paid)**, **Procure-to-Pay (P2P — everything from a company requesting to buy something to actually paying the supplier)**, and **Record-to-Report (R2R — the process of recording transactions and turning them into accurate financial statements)**.

These aren't narrow "supply chain processes." They're the connective processes that supply chain transactions flow through on the way to becoming a delivered order, a paid invoice, or a line on a financial statement. If Demand Planning, Supply Planning, and Warehouse Operations are the specialist functions, O2C/P2P/R2R are the plumbing that makes the whole company's transactions work end to end — across SAP, warehouse systems, transportation systems, and Finance systems — without people manually re-typing data at every handoff.

For a Solution Analyst, this is one of the most useful topics to know well. A huge share of "why doesn't this number match" and "why did this order get stuck" troubleshooting happens right at the seams of these processes — the exact spots where a sales order becomes a warehouse pick task, or a purchase order becomes a vendor invoice, or a goods receipt becomes a financial entry.

## Why this matters

Supply chain doesn't work alone. A truck can be loaded perfectly and delivered on time, but if the order never gets billed correctly because of a pricing data error, the company doesn't get paid — that's an O2C failure caused by a supply chain issue. A warehouse can receive goods perfectly, but if the receipt doesn't match the purchase order and invoice on price or quantity, Accounts Payable can't pay the supplier. Over time that can damage the relationship and even threaten future supply — that's a P2P failure caused by a supply chain issue.

These processes matter because they're where **supply chain, finance, and IT genuinely have to work as one system.** A Solution Analyst who only understands the warehouse or planning side, and not how a transaction flows into billing and financial reporting, will constantly be surprised by "downstream" problems that were actually predictable from the start.

## Business problem being solved

The problem these processes solve is simple to say and hard to do well: **one business event (a customer orders something, a company buys something) has to trigger a consistent, accurate, trackable chain of transactions across multiple systems and departments, without manual rework at every step.**

Without disciplined O2C/P2P/R2R processes:

- Orders get fulfilled but billed wrong, or billed but don't match what was actually delivered, causing lost revenue or customer disputes.
- Goods get received into inventory but the matching invoice never lines up, creating a backlog of unpaid (or wrongly paid) supplier invoices and straining supplier relationships.
- Financial statements don't reflect what actually happened in the supply chain — inventory values and costs drift from reality, making it hard for Finance to close the books confidently and quickly.
- Every exception (a damaged shipment, a short delivery, a mid-contract price change) becomes a manual fire drill instead of following a known fix.

## Business objectives

- Make sure every physical supply chain event (shipment, receipt, delivery) has a clean, timely, accurate financial transaction to match it.
- Cut down manual work and re-typing between systems (ERP, warehouse system, transportation system, client portals) to reduce errors and speed things up.
- Keep a clean, trackable record from customer order through cash collection, and from purchase request through supplier payment — meeting both day-to-day and compliance needs (like SOX controls, a US law requiring accurate financial reporting).
- Reduce Days Sales Outstanding (DSO — how long it takes to collect payment after a sale) and manage Days Payable Outstanding (DPO — how long the company takes to pay suppliers), both of which directly affect cash flow.
- Enable a fast, accurate financial close (Record-to-Report) by making sure the upstream operating data feeding it is already clean and matched.
- Provide a process that works whether daily transaction volume is 500 orders or 50,000 — important for a company like HAVI operating at national restaurant-chain scale.

## Where this fits in the end-to-end supply chain

O2C and P2P aren't a single stage in the supply chain — they run **alongside and through** almost every stage. This covers the customer-facing side (order capture through delivery through billing) and the supplier-facing side (buying through receiving through payment). R2R sits behind both, taking their outputs and turning them into financial statements.

```mermaid
flowchart LR
    subgraph O2C["Order-to-Cash"]
        A1[Order Capture] --> A2[Order Fulfillment/<br/>Warehouse Pick-Pack]
        A2 --> A3[Shipping/Delivery]
        A3 --> A4[Billing/Invoicing]
        A4 --> A5[Cash Collection]
    end

    subgraph SC["Core Supply Chain"]
        B1[Demand & Supply Planning] --> B2[Procurement]
        B2 --> B3[Manufacturing/Receiving]
        B3 --> B4[Warehouse Operations]
        B4 --> B5[Transportation/Distribution]
    end

    subgraph P2P["Procure-to-Pay"]
        C1[Requisition/<br/>Purchase Order] --> C2[Goods Receipt]
        C2 --> C3[Invoice Matching]
        C3 --> C4[Supplier Payment]
    end

    subgraph R2R["Record-to-Report"]
        D1[Journal Entries/<br/>Accruals] --> D2[Reconciliation]
        D2 --> D3[Financial Close]
        D3 --> D4[Reporting/Statements]
    end

    B2 -.triggers.-> C1
    B3 -.triggers.-> C2
    B4 -.feeds.-> A2
    B5 -.feeds.-> A3
    A5 -.posts to.-> D1
    C4 -.posts to.-> D1
```

Supply chain execution is the physical engine in the middle. O2C and P2P are the transaction wrappers around the customer side and supplier side. R2R is where it all lands financially.

## Stakeholders involved

- **Customer Service / Order Management** — handles order entry and problems on the O2C side (like a restaurant or client placing a restocking order).
- **Warehouse Operations** — does the physical pick/pack/ship work that O2C depends on.
- **Transportation/Logistics** — handles delivery and generates proof-of-delivery data needed for accurate billing.
- **Billing/Invoicing (Finance)** — turns fulfilled orders into accurate customer invoices.
- **Accounts Receivable** — manages collections, disputes, and matching payments to invoices.
- **Procurement/Sourcing** — owns requests, purchase orders, and supplier relationships on the P2P side.
- **Receiving (Warehouse/DC)** — records goods receipt, the physical trigger for P2P invoice matching.
- **Accounts Payable** — manages the three-way match (purchase order, receipt, invoice) and pays suppliers.
- **Controllership / General Ledger / Record-to-Report team** — owns journal entries, reconciliation, and the financial close.
- **IT / Systems Integration teams** — maintain the connections (often through middleware or direct system links) that let these processes flow without manual work.
- **Solution Analysts** — sit at the crossroads, turning business needs into system setup and fixing cross-system data issues.
- **External stakeholders** — customers/clients (like a restaurant chain's corporate and franchise accounts) on the O2C side, suppliers/co-packers on the P2P side.

## Inputs

- Customer master data (billing addresses, payment terms, pricing agreements, contract terms)
- Vendor/supplier master data (payment terms, bank details, approved supplier status)
- Sales orders / customer restocking orders
- Purchase orders and contracts
- Warehouse transaction data: picks, packs, shipments, goods receipts
- Transportation and proof-of-delivery data
- Pricing and contract terms (customer pricing, rebates, supplier pricing agreements)
- Tax and regulatory rules affecting invoicing (especially for cross-border or multi-state operations)
- Bank and payment processing data

## Outputs

- Customer invoices and billing documents
- Cash application records and accounts receivable aging reports
- Supplier payments and remittance details
- Three-way match exception reports (purchase order vs. receipt vs. invoice mismatches)
- Journal entries and accruals feeding the general ledger
- Financial statements and management reports (profit/loss and balance sheet impacts tied to inventory and cost of goods)
- Audit trails for compliance (SOX controls, internal audits, client billing disputes)
- Operational KPIs: order-to-delivery cycle time, invoice accuracy rate, DSO/DPO

## Common terminology

- **Order-to-Cash (O2C)** — the full process from customer order through fulfillment, billing, and cash collection.
- **Procure-to-Pay (P2P)** — the full process from purchase request through supplier payment.
- **Record-to-Report (R2R)** — the financial process of recording transactions and producing accurate financial statements.
- **Three-Way Match** — the P2P check that confirms a purchase order, goods receipt, and vendor invoice all agree before payment is released.
- **Two-Way Match** — a simpler check (just purchase order to invoice) sometimes used for lower-risk or service purchases.
- **Cash Application** — matching incoming customer payments to open invoices.
- **Days Sales Outstanding (DSO)** — the average number of days it takes to collect payment after a sale.
- **Days Payable Outstanding (DPO)** — the average number of days a company takes to pay its suppliers.
- **Accrual** — a financial entry that records a cost or revenue before the cash actually moves (like goods received but the invoice isn't processed yet).
- **Proof of Delivery (POD)** — documentation confirming a shipment was received, often required before billing.
- **Chargeback / Deduction** — a customer's dispute or short payment against an invoice (like deducting for a shortage or damaged goods claim).
- **Master Data Governance** — the discipline of keeping customer, vendor, product, and pricing data accurate and consistent across systems. This is the foundation both O2C and P2P depend on.
- **Middleware/Integration Layer** — the technical layer (like SAP PI/PO, Boomi, MuleSoft) that moves data between systems without manual work.

## Important KPIs

- **DSO (Days Sales Outstanding)** — how fast cash is collected after a sale; rising DSO can signal billing errors or disputes.
- **DPO (Days Payable Outstanding)** — how long the company takes to pay suppliers; needs to be balanced against keeping suppliers happy.
- **Invoice Accuracy Rate** — percent of invoices issued with no error or dispute, a direct sign of upstream order and fulfillment data quality.
- **Three-Way Match Exception Rate** — percent of purchase order/receipt/invoice sets that fail to match automatically, needing manual review.
- **Order-to-Cash Cycle Time** — total time from order placement to cash collection.
- **Perfect Order Rate** — orders delivered complete, on time, undamaged, and billed correctly — a combined KPI spanning supply chain and O2C.
- **Days to Close (Financial Close Cycle Time)** — how long R2R takes to close the books each period, strongly affected by how clean the upstream O2C/P2P data is.
- **Dispute/Deduction Rate and Aging** — how many unresolved customer billing disputes exist and how old they are, an early warning sign of process problems.
- **Touchless Transaction Rate** — percent of orders, invoices, and payments processed with no manual work, a key efficiency measure.

## Common business decisions

- When a three-way match fails (goods receipt quantity doesn't match the invoice), does Accounts Payable hold the whole payment, pay the matched portion, or send it to Procurement to sort out with the supplier first?
- If a client disputes a delivery (says it was short-shipped) but warehouse and transportation data show it was delivered in full, how does the investigation work, and who owns the proof (POD, warehouse records)?
- Should a repeated pricing data error (causing repeated invoice corrections) be fixed with a system control, a process change, or a data governance policy?
- When adding a new client or plant to the company's systems, does the O2C/P2P setup reuse existing templates, or does the new entity need custom setup?
- If DSO is rising for a specific client group, is the cause billing accuracy, credit terms, or genuine slow payment — and who owns fixing it?
- Should a manual, complex invoicing process for a tricky client (custom billing rules, rebates, multiple delivery locations) be automated, and is the cost worth it?
- When a supplier says they haven't been paid despite goods being received weeks ago, is the cause a receiving data error, a pricing mismatch, or a genuine payment backlog?

## Real-world examples

**Example 1 — billing discrepancy traced to master data.** A regional restaurant client keeps disputing invoices for one product, saying they're being billed the wrong price. The investigation finds a pricing record in the system that was never updated when a new contract price took effect three months earlier — the order was still pulling an old price list. The fix isn't just correcting the record. It also means issuing credit for three months of affected invoices and adding a check so future pricing updates get verified against active contracts.

**Example 2 — three-way match failure at scale.** A co-packer supplying a key ingredient starts shipping partial pallets during a raw material shortage, but the warehouse keeps recording full quantities received (an old habit from before the shortage). This creates a steady mismatch between goods receipt and invoice, causing dozens of invoices to fail the three-way match and pile up in Accounts Payable's queue. The real cause isn't a system bug — it's a gap in the receiving process. The fix: retrain the receiving team to record actual quantities precisely, and add a tolerance threshold so small, explainable differences don't block payment while bigger ones still get flagged.

**Example 3 — proof of delivery gap causing cash flow risk.** One client's invoices get disputed much more often than others, with the client saying shipments never arrived as billed. The investigation finds the carrier serving that region has weak proof-of-delivery tracking (paper signatures that often get lost or are hard to read), while other regions use an electronic system linked to the transportation system. This becomes a bigger process fix: requiring electronic proof of delivery from that carrier, not just fixing one invoice, to stop the same dispute pattern from repeating every month and dragging out DSO for that client.

## Enterprise systems involved

- **SAP ECC / SAP S/4HANA** — the backbone system for order management, billing, procurement, invoice checking (three-way match), and the general ledger at most large supply chain companies.
- **Oracle SCM Cloud / Oracle Fusion** — an alternative system providing similar O2C/P2P/R2R features.
- **Warehouse Management Systems (WMS)** — like Manhattan Associates or Blue Yonder WMS — feeding pick/pack/ship confirmations into O2C.
- **Transportation Management Systems (TMS)** — like Oracle TMS or SAP TM — feeding delivery confirmation and proof-of-delivery data.
- **Ariba / Coupa** — procurement and supplier network platforms supporting P2P, especially requesting purchases and submitting supplier invoices.
- **Middleware/Integration platforms** — SAP PI/PO, Boomi, MuleSoft — the plumbing connecting systems without manual re-entry.
- **EDI (Electronic Data Interchange)** — still heavily used for high-volume business transactions like customer orders (EDI 850), shipping notices (EDI 856), and invoices (EDI 810) between large partners like restaurant chains and their logistics companies.
- **Blackline / Trintech** — tools that automate financial close and reconciliation, supporting R2R.
- **Power BI / Tableau** — the reporting layer for DSO/DPO, exception aging, and process KPI dashboards.

## Data flow

```mermaid
sequenceDiagram
    participant CU as Customer/Client
    participant OM as Order Management
    participant WH as Warehouse (WMS)
    participant TR as Transportation (TMS)
    participant BI as Billing/AR
    participant SUP as Supplier
    participant PR as Procurement
    participant RC as Receiving
    participant AP as Accounts Payable
    participant GL as General Ledger/R2R

    Note over CU,BI: Order-to-Cash
    CU->>OM: Places order (EDI 850 or portal)
    OM->>WH: Order released for fulfillment
    WH->>TR: Pick/pack complete, ready to ship
    TR->>CU: Delivery + proof of delivery captured
    TR->>BI: Delivery confirmation triggers billing
    BI->>CU: Invoice issued (EDI 810)
    CU->>BI: Payment received
    BI->>GL: Cash application posted

    Note over PR,AP: Procure-to-Pay
    PR->>SUP: Purchase order issued
    SUP->>RC: Goods shipped and received
    RC->>AP: Goods receipt recorded
    SUP->>AP: Invoice submitted
    AP->>AP: Three-way match (PO, receipt, invoice)
    AP->>SUP: Payment issued
    AP->>GL: Payment posted

    Note over GL: Record-to-Report
    GL->>GL: Reconcile O2C and P2P postings
    GL->>GL: Financial close and reporting
```

## Common challenges

- **Master data quality as the root cause of most exceptions** — most O2C/P2P breakdowns trace back to wrong or outdated customer, vendor, product, or pricing data, not to broken process logic.
- **Manual workarounds becoming permanent** — a one-time manual fix for a difficult client or supplier often quietly becomes the permanent way of doing things because nobody circles back to build the proper fix.
- **Multi-entity and multi-system complexity** — a company managing multiple client contracts, each with different billing rules and system connections, has far more edge cases than a single-company operation.
- **EDI/integration failures that fail silently** — a dropped or broken EDI transaction can sit unnoticed for days without good monitoring, quietly causing orders to never get billed or invoices to never get paid.
- **Cross-functional ownership gaps** — when an issue spans Warehouse, Transportation, Billing, and Finance, it can bounce between teams for weeks without a clear owner.
- **Reconciliation lag hurting financial close** — if O2C and P2P exceptions aren't cleared before month-end, R2R inherits a backlog of unmatched items that delays the close and forces guesswork on accruals.
- **Balancing control rigor with speed** — three-way match and other controls exist for good reasons (fraud prevention, accuracy), but overly strict tolerances can create a huge amount of manual review for normal, explainable differences.

## Best practices

- Treat master data governance as an ongoing job, not a one-time cleanup — customer, vendor, pricing, and product data drift constantly and need active care.
- Build tolerance thresholds into matching processes (three-way match, invoice-to-order) so small, explainable differences clear automatically, saving manual review for real exceptions.
- Monitor integration points (EDI, middleware) proactively with alerts, so a failed transaction is caught in hours, not discovered weeks later when a customer or supplier complains.
- Assign clear ownership for exceptions that cross department lines (like a delivery dispute touching Warehouse, Transportation, and Billing) so they don't stall.
- Standardize setup templates for common client/vendor onboarding so adding a new client or supplier doesn't mean rebuilding the O2C/P2P setup from scratch each time.
- Regularly clear O2C and P2P exception queues before period-end close, instead of letting them pile up and slow down the financial close.
- Document the reason behind every manual workaround with an owner and a target fix date — otherwise workarounds become permanent, undocumented problems.

## How a Solution Analyst interacts with this topic

- **Requirements gathering** for new client or supplier onboarding — mapping their order formats, billing rules, and payment terms into the system's O2C/P2P setup.
- **Data mapping across systems** — building and maintaining the field-level mapping between ERP, warehouse, transportation, and EDI formats (like how a warehouse shipment confirmation maps to a billing document).
- **Troubleshooting stuck transactions** — a very common daily task: tracing why a specific order never got invoiced, or why a supplier invoice is stuck in the three-way match queue, following it across multiple systems.
- **Configuring master data** — setting up customer/vendor records, pricing, payment terms, and matching tolerances so transactions flow without manual work.
- **Writing specs** for process or system improvements — like automating a manual billing exception pattern, or adding a new EDI transaction type for a new trading partner.
- **Testing (UAT)** — checking that a new client's order-to-cash flow, or a new supplier's procure-to-pay flow, works correctly end to end before go-live, often running test transactions through the whole chain.
- **Reconciling data across systems** — a recurring task is explaining differences between what the warehouse system says shipped, what the ERP billed, and what Finance's ledger shows.
- **Building exception and KPI reporting** — dashboards tracking three-way match exception rates, DSO/DPO trends, and dispute aging for leadership.
- **Supporting audit and compliance reviews** — providing proof of process controls (like three-way match enforcement) for SOX or internal audits.

## Common interview/workplace questions

1. **"Walk me through the Order-to-Cash process."** — Name the stages (order capture, fulfillment, shipping, billing, cash collection) and point out where supply chain data (warehouse, transportation) feeds into finance.
2. **"What is a three-way match and why does it matter?"** — Explain it checks that the purchase order, goods receipt, and invoice all agree before payment, protecting against overpayment, fraud, and errors.
3. **"Tell me about a time you traced a data mismatch across multiple systems."** — Have a specific story: name the systems (like warehouse vs. ERP vs. transportation), the root cause (often master data or timing), and the fix.
4. **"How would you handle a customer billing dispute?"** — Talk about gathering evidence (proof of delivery, warehouse records), working across teams, and fixing the root cause instead of just correcting one invoice.
5. **"What's the difference between Order-to-Cash and Procure-to-Pay?"** — O2C is customer-facing (order through cash collection); P2P is supplier-facing (request through payment); both eventually post into Record-to-Report.
6. **"Why does master data matter so much in these processes?"** — Most O2C/P2P exceptions trace back to inaccurate or outdated customer, vendor, product, or pricing data, not bugs in the process logic.
7. **"How does DSO or DPO relate to supply chain performance?"** — DSO reflects billing accuracy and dispute rates, often driven by delivery accuracy. DPO reflects payment terms and three-way match efficiency. Both tie directly to how cleanly supply chain transactions flow through the process.
8. **"How would you approach onboarding a new client or supplier into these processes?"** — Talk about gathering requirements on their specific terms and formats, using standard templates where possible, and thorough testing across the full transaction chain before go-live.

## Summary

Order-to-Cash, Procure-to-Pay, and Record-to-Report are the enterprise processes that turn physical supply chain events — a shipment delivered, goods received — into accurate financial results: an invoice paid, a supplier paid, a financial statement that reflects reality. They cut across every department and system a Solution Analyst will touch, and most real-world troubleshooting in a supply chain company happens at the seams of these processes, especially where master data goes stale or systems fail to hand off data cleanly. Understanding these processes well — not just the supply chain work in the middle, but the customer- and supplier-facing wrappers around it — is what separates an analyst who can explain "why didn't this order get billed" from one who can only explain "why didn't this order ship."

## Related Topics

- [End-to-End Supply Chain](01-End-to-End-Supply-Chain.md)
- [Master Data](16-Master-Data.md)
- [Enterprise Systems](17-Enterprise-Systems.md)
- [Procurement](07-Procurement.md)
- [Integrated Business Planning](14-Integrated-Business-Planning.md)
- [Supply Chain KPIs](18-Supply-Chain-KPIs.md)
