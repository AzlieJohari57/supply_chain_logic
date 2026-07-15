# HAVI Senior Solution Analyst — Interview Practice Q&A

**Role:** Senior Solution Analyst – Supply Chain Planning
**Location:** HAVI TechHUB, Kuala Lumpur
**Reports to:** Christian Kotthoff (Senior Manager, Solution Architecture)
**Focus:** ~70% technical, ~30% behavioral (per recruiter)

> **How to use this doc:** Read each question, cover the answer, attempt it out loud, then check. The goal isn't to memorize — it's to internalize the *structure* of a good answer so you can adapt it to whatever they actually ask.

---

## Table of Contents

1. [Requirements Analysis & Solution Design](#1-requirements-analysis--solution-design)
2. [Data Engineering Concepts](#2-data-engineering-concepts)
3. [SQL & PL/SQL Reading](#3-sql--plsql-reading)
4. [System Integration & Interface Design](#4-system-integration--interface-design)
5. [Vendor / 3rd-Party Management](#5-vendor--3rd-party-management)
6. [Effort Estimation & Project Management](#6-effort-estimation--project-management)
7. [Azure & Cloud Technologies](#7-azure--cloud-technologies)
8. [Agile & SDLC](#8-agile--sdlc)
9. [Supply Chain Planning Domain](#9-supply-chain-planning-domain)
10. [Behavioral Questions](#10-behavioral-questions)
11. [Curveballs & "Tell Me About a Time"](#11-curveballs--tell-me-about-a-time)

---

## 1. Requirements Analysis & Solution Design

### Q1.1 — Walk me through how you take a business requirement and turn it into a technical specification.

**Structure your answer in five clear phases:**

1. **Clarify the requirement.** Before any solutioning, I ask: What problem are we solving? Who's affected? What does success look like? What's the current pain — is it data accuracy, speed, manual effort, missing visibility? I also ask what's *not* in scope to prevent creep.

2. **Analyze the current state.** I map the existing systems, data sources, and process flow. I look at what data exists, who owns it, how it currently moves, and where the gaps are. I also check if a similar capability exists elsewhere I can extend rather than rebuild.

3. **Document the functional spec.** Written in business language — what the solution will do, the inputs, outputs, user interactions, business rules, and success criteria. I get sign-off from the business stakeholders before going deeper.

4. **Translate to a technical spec.** Data flow diagrams, source-to-target mappings, interface contracts (payload, frequency, error handling), data model changes, validation rules, and any infrastructure needs. I include assumptions and open questions explicitly.

5. **Review both ways.** Walk the technical spec back to the business in plain English ("here's how it will actually behave") and walk the functional intent forward to the developers ("here's *why* this matters"). That two-way review catches misalignment early.

**Then I'd give a specific example** — a real case from your past work where you did this end-to-end.

---

### Q1.2 — A business stakeholder gives you a vague request: "Our supply forecasts are inaccurate, can you fix it?" What do you do?

> This question tests whether you jump to solutioning or do proper discovery.

**Don't propose a solution yet.** Run a discovery conversation:

- **Define "inaccurate":** Compared to what baseline? Forecast vs actuals deviation by how much? Across all SKUs or specific ones? Recent or longstanding?
- **Scope the impact:** What decisions are being made on these forecasts? Procurement? Warehouse capacity? Driver scheduling? That tells me the real business cost.
- **Trace the data:** Where does the forecast input come from? Sales history, promotions, seasonality? Is the issue *input data quality*, *the forecasting model*, *manual overrides*, or *interpretation*?
- **Find the smallest test:** Is there a specific product category or region where the inaccuracy is worst? Starting there gives me a focused scope.

Only after that do I propose options — usually with a cost/time estimate range, not a single number, and noting the assumptions.

**Key phrase to use:** "I want to make sure I understand the actual problem before I propose a solution, because the right answer depends heavily on whether this is a data issue, a model issue, or a process issue."

---

### Q1.3 — How do you know when a requirement is "ready" for development?

A requirement is dev-ready when:

- **Business outcome is clear** — what success looks like, measurable if possible
- **Functional behavior is specified** — inputs, outputs, business rules, edge cases
- **Data sources are identified** — and the mappings documented
- **Interfaces are defined** — what talks to what, payload, frequency, error handling
- **Non-functional requirements are stated** — performance, volume, availability needs
- **Acceptance criteria are written** — so testing has something concrete to verify
- **Assumptions and dependencies are listed** — what could derail this
- **Effort estimate has been reviewed** — and the requestor knows the cost/time

If any of these are missing, I flag them rather than start coding around the gaps.

---

## 2. Data Engineering Concepts

### Q2.1 — Explain the difference between ETL and ELT, and when you'd use each.

**ETL — Extract, Transform, Load.** Data is pulled from source, transformed in a middle/staging layer, then loaded into the target (typically a data warehouse). The transformation happens *before* it lands.

- **Use when:** Target system has limited compute, you need to enforce strict data quality before landing, or compliance requires data to be cleaned/masked before storage.

**ELT — Extract, Load, Transform.** Data is pulled and loaded into the target *first* (often a data lake or lakehouse), then transformed in place using the target's compute.

- **Use when:** You have a powerful cloud platform like Databricks or Snowflake, you want to keep raw data for replay/audit, or downstream needs change often and you want flexibility.

**Modern Azure-heavy stacks (like HAVI's TechHUB) lean ELT** — land raw data in the lake, then transform with Databricks. Bronze/Silver/Gold layering is essentially structured ELT.

---

### Q2.2 — What is data mapping, and walk me through how you'd produce a mapping document.

**Data mapping** is the documented relationship between fields in a source system and a target system, including any transformations applied along the way.

**How I'd produce one:**

1. **Inventory both ends.** Pull the schema of the source — field names, data types, nullability, sample values. Same for the target.
2. **Match fields.** Some are 1:1 (`customer_id` → `cust_id`). Some need transformation (date format `DD-MM-YYYY` → `YYYY-MM-DD`). Some are derived (target `full_name` = source `first_name` + " " + `last_name`).
3. **Document the rules.** For each target field: source field(s), transformation logic, default value if null, validation rules.
4. **Handle edge cases.** Unit conversions, currency conversions, code lookups (source uses "M/F", target uses "MALE/FEMALE"), truncation rules if lengths differ.
5. **Define rejects.** What happens when a row can't be mapped — skip, default, fail the batch, route to an error queue?
6. **Review with both sides.** Source data owner confirms the source side; target system owner confirms the target side.

A good mapping doc looks like a spreadsheet with: Target field | Target type | Source field | Source type | Transformation rule | Validation | Notes.

---

### Q2.3 — Explain data modelling. What's the difference between conceptual, logical, and physical models?

- **Conceptual model** — high-level entities and relationships. "We have Customers, Orders, Products, Shipments. A Customer places Orders. An Order contains Products. Shipments fulfill Orders." No data types, no system specifics. This is what you discuss with business stakeholders.

- **Logical model** — adds attributes, primary/foreign keys, and detail, but stays technology-agnostic. Customer has `customer_id` (PK), `name`, `email`, `created_date`. Order has `order_id` (PK), `customer_id` (FK), `order_date`, `status`. Normalized.

- **Physical model** — the actual database implementation. Specific data types (`VARCHAR(255)` vs `TEXT`), indexes, partitioning, storage. May intentionally denormalize for performance.

**Star vs Snowflake schema** (worth knowing):
- **Star schema:** central fact table (e.g., `fact_sales`) with dimensions (`dim_product`, `dim_date`, `dim_store`) directly attached. Denormalized for query speed.
- **Snowflake schema:** dimensions are further normalized into sub-dimensions. Saves space, slower queries.

In supply chain planning, you'd typically see star schemas in the analytics layer — fact tables for shipments, inventory, demand, with dimensions for product, location, time, customer.

---

### Q2.4 — What's the Medallion architecture?

A layered approach to organizing data in a lakehouse:

- **Bronze (raw):** Data lands as-is from source systems. No transformations, no cleaning. Preserves history for replay and audit. Typically schema-on-read.
- **Silver (cleaned/conformed):** Validated, deduplicated, standardized. Joins between sources may happen here. Data quality rules enforced. This is your trusted, queryable layer.
- **Gold (curated/business-ready):** Aggregated, modelled for specific business use cases. Star schemas, KPIs, ready for BI tools and consumption.

**Why it matters here:** HAVI's KL TechHUB is hiring data engineers explicitly to build "curated datasets (data products) on Azure Databricks" — that's Gold layer thinking. As a solution analyst, you'd be specifying what the Silver and Gold layers need to look like to serve planning use cases.

---

### Q2.5 — How do you ensure data quality in a pipeline?

Data quality has dimensions — name them:

- **Accuracy** — does it match reality? (verify against source of truth)
- **Completeness** — are required fields populated? (null checks)
- **Consistency** — does it match across systems? (reconciliation)
- **Timeliness** — is it fresh enough for the business need? (freshness SLA)
- **Uniqueness** — are there duplicates? (PK / dedup logic)
- **Validity** — does it conform to expected formats/ranges? (regex, range checks)

**How you build it in:**

1. **At ingestion:** schema validation, row counts, file-arrival monitoring.
2. **In transformation:** business-rule checks (e.g., `order_quantity > 0`, `delivery_date >= order_date`).
3. **Post-load:** reconciliation against source totals, alerting on anomalies.
4. **Observability:** dashboards showing pipeline health, freshness, rejection rates.
5. **Quarantine:** bad rows go to an error table for review, not into Silver/Gold.

---

## 3. SQL & PL/SQL Reading

> The JD says: *"Basic Oracle database and PL/SQL skills (being able to read PL/SQL source code)."* You don't need to write it fluently. You need to read it and explain it.

### Q3.1 — Walk me through what this query does:

```sql
SELECT
    p.product_category,
    w.warehouse_region,
    SUM(s.quantity_shipped) AS total_shipped,
    AVG(s.lead_time_days) AS avg_lead_time
FROM shipments s
INNER JOIN products p ON s.product_id = p.product_id
INNER JOIN warehouses w ON s.warehouse_id = w.warehouse_id
WHERE s.shipment_date >= ADD_MONTHS(SYSDATE, -3)
  AND s.status = 'COMPLETED'
GROUP BY p.product_category, w.warehouse_region
HAVING SUM(s.quantity_shipped) > 1000
ORDER BY total_shipped DESC;
```

**How to read it out loud:**

> "This query reports on completed shipments from the last three months, grouped by product category and warehouse region. It joins three tables — shipments, products, and warehouses — using their ID keys. For each category/region combination, it calculates total quantity shipped and average lead time. It only includes combinations where total shipped exceeds 1,000 units, and sorts the results by total shipped, highest first. This would be useful for, say, identifying high-volume product/region combinations to optimize."

**Show your reading process:** start with `FROM` and `JOIN`s (what data is being combined), then `WHERE` (filters), then `GROUP BY` and aggregates (how it's summarized), then `HAVING` (post-aggregation filter), then `SELECT` and `ORDER BY` (what's returned).

---

### Q3.2 — What does this PL/SQL procedure do?

```sql
CREATE OR REPLACE PROCEDURE update_inventory_status (
    p_warehouse_id IN NUMBER,
    p_threshold    IN NUMBER DEFAULT 50
) AS
    v_count NUMBER := 0;
BEGIN
    FOR rec IN (
        SELECT product_id, current_stock
        FROM inventory
        WHERE warehouse_id = p_warehouse_id
    ) LOOP
        IF rec.current_stock < p_threshold THEN
            UPDATE inventory
            SET stock_status = 'LOW',
                last_updated = SYSDATE
            WHERE product_id = rec.product_id
              AND warehouse_id = p_warehouse_id;
            v_count := v_count + 1;
        END IF;
    END LOOP;

    COMMIT;

    DBMS_OUTPUT.PUT_LINE('Updated ' || v_count || ' products to LOW status.');

EXCEPTION
    WHEN OTHERS THEN
        ROLLBACK;
        DBMS_OUTPUT.PUT_LINE('Error: ' || SQLERRM);
        RAISE;
END;
```

**How to read it:**

> "This is a stored procedure named `update_inventory_status`. It takes two inputs: a warehouse ID, and a stock threshold that defaults to 50 if not provided. It loops through every product in inventory for that warehouse. For each product, if the current stock is below the threshold, it updates that product's status to 'LOW' and timestamps it. It keeps a counter of how many were updated and prints that at the end. If anything fails, it rolls back the transaction, logs the error, and re-raises it so the calling system knows something went wrong. Essentially: a batch job to flag low-stock items in a warehouse."

**Key PL/SQL constructs to recognize:**

| Construct | What it does |
|-----------|-------------|
| `IN` / `OUT` parameters | Inputs vs outputs of the procedure |
| `DEFAULT` | Parameter has a fallback value |
| `FOR rec IN (...) LOOP` | Implicit cursor loop — iterates through query results |
| `IF ... THEN ... END IF` | Conditional logic |
| `COMMIT` / `ROLLBACK` | Transaction control |
| `EXCEPTION WHEN OTHERS` | Catch-all error handler |
| `SQLERRM` | Built-in: the error message |
| `RAISE` | Re-throws the exception to caller |
| `DBMS_OUTPUT.PUT_LINE` | Prints to console (debugging) |
| `:=` | Assignment operator |
| `||` | String concatenation |

---

### Q3.3 — A query is returning duplicate rows. How do you debug it?

1. **Confirm it's actual duplicates** (every column identical) vs apparent duplicates (some column differs and you didn't notice). Run `SELECT col1, col2, ..., COUNT(*) FROM ... GROUP BY ... HAVING COUNT(*) > 1` on the suspected keys.
2. **Check the joins.** Most often the cause is a join to a table where the join key isn't unique — a one-to-many that you treated as one-to-one. Look for `JOIN` conditions on non-unique columns.
3. **Inspect intermediate results.** Run the query with just the first two tables joined, count rows. Add the next join, count rows. The step where the count jumps unexpectedly is your culprit.
4. **Look for missing filter conditions** — sometimes a status filter or an "active record" flag is missing, pulling historical versions of a record.
5. **Fix it appropriately:** either tighten the join condition, add `DISTINCT` (band-aid — use cautiously), aggregate with `GROUP BY`, or filter to the right version with a `ROW_NUMBER()` over partition.

---

### Q3.4 — A query is slow. What do you check?

- **Look at the execution plan** (`EXPLAIN PLAN` in Oracle). Full table scans on large tables are usually the suspect.
- **Indexes:** is there an index on the columns in `WHERE` and `JOIN`? If not, that's often the fix.
- **Functions on indexed columns** — e.g., `WHERE UPPER(name) = 'JOHN'` defeats an index on `name`. Use a function-based index or rewrite.
- **Data volume:** is the table growing? Was the query fine last year? Partitioning might help.
- **Joins:** joining huge tables together — can you filter first, then join? Subqueries / CTEs can help.
- **Statistics:** are table stats up to date? Stale stats lead to bad execution plans.

You don't need to be a DBA — but knowing the vocabulary (execution plan, index, full scan, statistics) shows you can have the conversation.

---

## 4. System Integration & Interface Design

### Q4.1 — You need to integrate a new planning system with an existing warehouse management system. How do you approach the interface design?

**Define the contract first:**

1. **What data flows where?** Is it one-way or bidirectional? What triggers it — schedule, event, on-demand?
2. **Choose the integration pattern:**
   - **API (REST/SOAP):** real-time, request/response — good for small payloads, low latency
   - **Message queue (Kafka, Service Bus):** asynchronous, decoupled — good for events, high volume, system independence
   - **Batch file (SFTP, blob storage):** scheduled, large volume — good for bulk transfers, simple, but high-latency
   - **Database link / direct query:** tight coupling — usually avoid
3. **Define payload structure** — fields, types, required vs optional, format (JSON, XML, CSV).
4. **Frequency & volume** — how often, how many records per cycle, peak load.
5. **Error handling** — what if the target is down? Retries? Dead-letter queue? Manual reprocess?
6. **Idempotency** — if the same message is sent twice (network retry), does the target handle it without duplicating effects? Critical for inventory-type data.
7. **Security** — authentication (OAuth, API key, certificate), encryption in transit (TLS), data masking if needed.
8. **Monitoring** — how do we know it's working? Heartbeat? Lag metrics? Reconciliation reports?
9. **SLA** — agreed latency, throughput, availability.
10. **Versioning** — how do we change the contract without breaking the consumer?

---

### Q4.2 — What's idempotency and why does it matter in supply chain integrations?

**Idempotency** = the same operation produces the same result no matter how many times you apply it. Sending a message twice has the same effect as sending it once.

**Why it matters in supply chain:**

Imagine a "decrement inventory by 5 units" message. If a network glitch causes it to be retried and processed twice, you've now decremented by 10. Or a "create shipment" message processed twice creates duplicate shipments — and duplicate driver dispatches.

**How to design for it:**

- Use **unique business keys** on every message (e.g., `shipment_id`, `transaction_id`).
- The receiving system checks: "Have I already processed this ID? If yes, ignore. If no, process and record."
- Prefer **state-setting** ("set inventory to 95") over **delta** ("subtract 5") where possible — state-setting is naturally idempotent.

This is exactly the kind of detail that separates a senior analyst from a junior one. Drop it if it fits.

---

### Q4.3 — A daily batch file from a 3rd-party arrives but is half-empty one morning. The downstream forecast is now wrong. How do you handle it?

**Triage first, fix later.**

1. **Stop the bleeding.** Hold the downstream forecast process — don't let bad data propagate. Notify business users that today's forecast is delayed.
2. **Diagnose:** Is the file truncated (network/transfer issue)? Or is the source system itself producing partial data (their issue)? Check the file size, record count, and compare to historical norms.
3. **Reach out to the 3rd-party** with specifics — file name, time received, row count vs expected, and ask them to confirm whether the issue is on their end.
4. **Decide on the response:**
   - If their data is bad → wait for resend, communicate ETA to business.
   - If our pipeline is bad → fix, reprocess, communicate.
   - If it's recoverable from yesterday's data + manual adjustments → do that as a stopgap.
5. **Prevent recurrence.** Add validation: row count threshold, file size threshold, alerting before downstream consumes it. A data quality check should have caught this *before* it broke the forecast.
6. **Post-incident:** document what happened, what was changed, who was informed. This is also a relationship-building moment with the vendor.

---

## 5. Vendor / 3rd-Party Management

### Q5.1 — How do you hand off a specification to a 3rd-party developer to maximize the chance they build the right thing?

1. **Write the spec assuming they don't know your business context.** Be explicit about *why* something is needed, not just *what*.
2. **Include examples.** Sample input data, sample expected output, edge cases. A test case is worth ten paragraphs.
3. **Define done.** Acceptance criteria — specific, testable conditions.
4. **Walk them through it live.** A 30-minute kickoff call where they ask questions catches misunderstandings that would otherwise show up in delivery.
5. **Set checkpoints, not just a deadline.** Reviewing at 25% and 75% complete catches drift early. "Show me the data model before you build the pipeline."
6. **Be available for questions.** A spec is never 100% complete — your responsiveness during build directly affects quality.
7. **Document decisions.** When they ask a question and you answer in chat, append it to the spec so the next person knows.

---

### Q5.2 — A vendor delivers code that technically meets the spec but uses a custom approach that won't fit your existing architecture. What do you do?

**This is the "gatekeeper" question — the JD explicitly mentions it.**

1. **Don't reject reflexively.** First understand *why* they made that choice — maybe they saw something legitimate.
2. **Frame the concern.** "The solution works, but our existing architecture uses pattern X for this kind of data flow. Diverging means we'd have two patterns to maintain, plus integration complexity. Can we discuss?"
3. **Quantify the cost.** Maintenance burden, onboarding cost for future engineers, risk of inconsistency. The vendor's deliverable being "done" doesn't capture the long-term cost.
4. **Propose the alternative.** Show them the existing pattern with documentation. Often they'll happily adopt it once they see it.
5. **If they push back:** escalate to the Solution Owner. The decision to allow custom needs to be conscious, documented, and approved — not a default.
6. **Update the spec for next time.** If the standard wasn't clear in the spec, that's a lesson — make it explicit in your template.

The JD literally says: *"ensure to follow best practices and design patterns used for existing processes while avoiding custom solution designs wherever possible."* This is exactly what they're asking.

---

### Q5.3 — How do you review a vendor's deliverable?

**Layered review:**

1. **Spec compliance** — does it do what the spec said? Walk through each acceptance criterion.
2. **Functional testing** — try the happy path, then edge cases. Empty inputs, max inputs, invalid inputs.
3. **Data quality** — for data-related deliverables, run reconciliation: row counts, sums of key metrics, sample row inspection vs source.
4. **Code/design review** — does it follow conventions? Naming, structure, comments, error handling. Are there hardcoded values that should be config?
5. **Performance** — does it run within expected time/cost for typical and peak loads?
6. **Documentation** — is there enough that someone else could maintain this?
7. **Standards compliance** — does it use the established patterns and tools (the gatekeeper check)?

Findings go back as: severity (must-fix / should-fix / nice-to-have), description, suggested resolution.

---

## 6. Effort Estimation & Project Management

### Q6.1 — How do you estimate effort for a change request?

**My approach — never give a single number from gut feel:**

1. **Decompose the work** into tasks: analysis, design, dev, testing, deployment, documentation, vendor coordination, business UAT support.
2. **For each task, estimate a range** — best case, expected, worst case. Be honest about unknowns.
3. **Anchor to past work.** "We did something similar last quarter that took X weeks — this is similar in scope but adds Y, so estimate is X + 20%."
4. **Add a buffer for unknowns** (typically 20-30% for new types of work).
5. **List assumptions explicitly.** "Estimate assumes the source data is clean, the vendor has capacity in week 2, and no scope change."
6. **List dependencies.** "Blocked if the upstream team hasn't finished their migration."
7. **Communicate as a range with caveats**, not a single point estimate. "3–4 weeks, assuming X, Y, Z. If any assumption breaks, here's the impact."

The JD says: *"Inform the requestor of the cost and time estimate."* This shows you take that responsibility seriously.

---

### Q6.2 — You're managing a small change. Halfway through, the scope grows. What do you do?

1. **Stop and assess** — is the new scope genuinely necessary or is it nice-to-have? Push back on the latter.
2. **Re-estimate.** Show the requestor the new cost and time impact in concrete terms.
3. **Offer options:**
   - Option A: keep original scope, deliver on time, address the new request as a follow-up
   - Option B: expand scope, push the delivery date
   - Option C: descope something else of equal effort to keep the date
4. **Get a decision in writing** (email, ticket update). Don't proceed on vague "yeah let's add it."
5. **Update the spec and stakeholders.** Whoever is downstream of this delivery needs to know.

The principle: scope changes are a business decision, not a technical one. Your job is to surface the trade-off clearly, not to absorb it silently.

---

## 7. Azure & Cloud Technologies

> JD lists these as **desired** — be conversational, don't claim deep expertise unless you have it. If asked about something you haven't used, bridge: "I haven't used X directly but I understand the concept and how it fits — based on my work with Y..."

### Q7.1 — What is Azure Data Factory and how does it fit in a data pipeline?

Azure Data Factory (ADF) is a cloud orchestration service — it moves and transforms data between sources and destinations. Think of it as the conductor for data pipelines.

**Key concepts:**

- **Linked Services** — connections to data sources/sinks (databases, blob storage, APIs)
- **Datasets** — the data structures within those services (a specific table, file, etc.)
- **Pipelines** — sequences of activities (copy data, run a notebook, call a stored procedure)
- **Activities** — individual steps (Copy, Lookup, ForEach, If Condition, Execute Pipeline)
- **Triggers** — schedule-based, event-based (file arrived in blob), or manual
- **Integration Runtime** — the compute that actually executes — Azure-hosted or self-hosted (for on-prem connectivity)

**In a typical HAVI-style flow:** ADF picks up files from various source systems on a schedule, lands them in Azure Data Lake (Bronze layer), then triggers Databricks notebooks to transform them through Silver and Gold layers, with monitoring and alerting on each step.

---

### Q7.2 — What is Databricks?

A unified data and analytics platform built on Apache Spark, hosted on Azure (and AWS/GCP). Used for data engineering, machine learning, and analytics at scale.

**Key concepts:**

- **Notebooks** — interactive code (Python, SQL, Scala, R) for development and exploration
- **Clusters** — the compute that runs your code; can be autoscaling
- **Delta Lake** — the storage layer; brings ACID transactions, time travel, schema enforcement to data lakes
- **Workflows** — orchestration within Databricks for production jobs
- **Unity Catalog** — governance layer for data and AI assets

**Why it matters:** HAVI's KL TechHUB is hiring data engineers specifically to build on Azure Databricks — this is the core processing platform. Knowing the vocabulary even at a conceptual level lets you have credible conversations.

---

### Q7.3 — What's the difference between Azure Key Vault, Active Directory, and Azure Functions?

Quick definitions:

- **Azure Key Vault** — secure storage for secrets (passwords, API keys, connection strings, certificates). Applications retrieve secrets at runtime instead of hardcoding them.
- **Azure Active Directory (Entra ID)** — identity and access management. Who can sign in, who can access what resource, single sign-on, service principals for app-to-app auth.
- **Azure Functions** — serverless compute. Run code (event-driven, short-lived) without managing servers. Good for lightweight transformations, webhooks, scheduled small jobs.

**In a pipeline:** ADF authenticates to a source database using a connection string stored in Key Vault, accessed via a service principal managed in Active Directory. An Azure Function might be called to handle a specific transformation or webhook trigger.

---

### Q7.4 — You've used [tool X] but not Azure Databricks. How would you approach learning it?

**Genuine answer that signals fast learning:**

> "I'd start with the conceptual layer — what problem is it solving, what are the primary objects (clusters, notebooks, Delta tables, workflows). I'd take the official Databricks Academy fundamentals course in the first week — it's free and structured. Then I'd build something small end-to-end on the platform: read a CSV from blob storage into a Bronze Delta table, transform it to a Silver table with PySpark, then a Gold aggregation. From there I'd shadow a teammate on a real production pipeline before owning my own. I'd also identify a colleague to be my technical buddy for questions — much faster than reading docs in isolation."

Shows: structured approach, willing to learn on own time, knows the resources exist, plans real practice, leverages teammates appropriately.

---

## 8. Agile & SDLC

### Q8.1 — Walk me through SDLC and where you fit as a Solution Analyst.

**The phases:**

1. **Analysis** — gather and understand requirements. *You lead.*
2. **Design** — solution architecture, functional/technical specs, data models, interface contracts. *You lead.*
3. **Configuration / Development** — actual build. *Vendor or in-house dev team builds; you support with clarifications, decisions, spec updates.*
4. **Testing** — unit, integration, user acceptance. *You support — review test plans, validate against requirements, help reproduce/triage issues.*
5. **Deployment** — release to production. *You coordinate cutover, communicate to stakeholders, support smoke testing.*
6. **Rollout / Hypercare** — monitor early production use, fix urgent issues. *You're the first line for business questions and triage.*
7. **Lifecycle Management** — ongoing maintenance, enhancements, eventual retirement. *You manage smaller changes as mini-projects.*

**Key phrase:** "I'm involved across the lifecycle, with the heaviest hands-on ownership in analysis, design, and review — and I support development, testing, and rollout from a quality-assurance and continuity perspective."

---

### Q8.2 — What does agile look like for someone in your role?

For a solution analyst supporting a planning solution:

- **Backlog refinement** — I work with the product owner / solution owner to break down upcoming work into clear, dev-ready stories with acceptance criteria.
- **Sprint planning** — I help the team understand the technical scope of stories, flag dependencies, advise on what's realistic.
- **During the sprint** — I'm the go-to for clarifications, run quick spikes on unknowns, review work in progress.
- **Reviews/demos** — I help validate the increment meets the original intent.
- **Retros** — surface process issues, especially around vendor handoffs and spec quality.

The JD specifies: *"capability of supporting agile project teams by providing advice and guidance on opportunities, impact, and risks."* You're not the scrum master — you're the technically-grounded analyst the team relies on for "if we do X, what breaks?"

---

### Q8.3 — A developer says "this story is impossible as written." What do you do?

1. **Don't argue.** Get the technical detail of *why*. Often the issue is a constraint you didn't know about (a system limit, a dependency, an integration boundary).
2. **Re-examine the underlying business need.** What was the requestor actually trying to achieve? There's almost always more than one way to solve a real problem.
3. **Brainstorm alternatives together.** What's a 70% solution that's buildable? Can the requirement be split into a deliverable now and a stretch goal later?
4. **Take the options back to the business.** Don't decide unilaterally on a downgrade — present options with trade-offs.
5. **Update the spec** based on what's agreed.

Avoid two failure modes: blindly trusting the dev ("impossible" sometimes means "hard and I don't want to") or blindly pushing back ("just make it work"). Neither builds the trust this role depends on.

---

## 9. Supply Chain Planning Domain

### Q9.1 — What do you understand about supply chain planning at a company like HAVI?

HAVI is essentially the end-to-end supply chain for big restaurant and retail brands — think McDonald's as the famous example. Supply chain planning at this scale involves:

- **Demand planning** — forecasting how much of each product each customer location will need. Driven by historical sales, seasonality, promotions, local events.
- **Supply planning** — ensuring product is procured and positioned in the right warehouses to meet that demand. Connects procurement, inventory, transportation.
- **Inventory optimization** — balancing service level (no stockouts) against carrying cost.
- **Transportation planning** — efficient routing, vehicle utilization, delivery scheduling. Especially tricky for cold-chain (temperature controlled).
- **S&OP (Sales & Operations Planning)** — the monthly process that aligns demand, supply, and financial plans across the business.

**For a solution analyst:** these processes are supported by planning systems (often specialized tools or modules) that consume data from ERP, WMS, transportation systems, and produce plans that flow back to those systems. Your job is making sure that data flows correctly, the planning logic is implemented faithfully, and the outputs are trusted.

---

### Q9.2 — Why is data integration especially hard in supply chain?

- **Many systems, many owners.** ERP, WMS, TMS, planning tools, customer EDI, vendor portals — each with its own data model.
- **Multiple parties.** Suppliers, customers, 3PLs — each with different formats, frequencies, levels of digital maturity.
- **Real-time matters.** Stockout decisions, dispatch decisions can't wait for a daily batch.
- **Volume.** Thousands of SKUs × hundreds of locations × continuous transactions = high data velocity.
- **Master data hell.** Same product, three different codes across systems. Different unit-of-measure conventions. Currency, language, regional variations.
- **Trust is hard-won.** Planners won't use a forecast they don't trust — and one bad cycle of bad data can erode months of confidence.

This is *why* the JD emphasizes data integration, mapping, and data quality so heavily.

---

### Q9.3 — What's "cold chain" and why does it matter?

Cold chain = temperature-controlled logistics — keeping products within a specified temperature range from origin to destination. Critical for frozen food, refrigerated goods, pharmaceuticals.

**Why it matters for planning:**

- Capacity constraints — refrigerated warehouse space and reefer trucks are limited and expensive.
- Time sensitivity — perishable products have shelf-life constraints that affect routing decisions.
- Compliance — temperature excursions can mean product loss, audit issues, customer claims.
- Data implications — temperature monitoring data adds another integration layer.

HAVI is a recognized leader in this space — mentioning it shows you've read up on their business.

---

## 10. Behavioral Questions

> Use **STAR**: Situation, Task, Action, Result. Spend most of your time on Action.

### Q10.1 — Tell me about a time you translated a complex business requirement into a technical solution.

**Structure:**

- **Situation:** Set the context briefly. "At [company], the [team] needed [outcome]. The existing process was [pain]."
- **Task:** Your specific role. "I was responsible for analyzing the requirement and designing the solution."
- **Action:** The bulk of your answer. Walk through how you clarified, analyzed, designed, documented, handed off. Mention specific tools, conversations, decisions.
- **Result:** Measurable outcome. Time saved, accuracy improved, cost reduced, stakeholders satisfied. Quantify if you can.

**Prepare 2-3 of these stories** that can be reshuffled for different questions.

---

### Q10.2 — Tell me about working with a distributed team across time zones.

HAVI's KL TechHUB supports a Europe-anchored organization (Portugal, Germany, Poland). They'll absolutely ask this.

**Key points to hit:**

- **Async-first communication** — write things down, decisions in writing, not just verbal.
- **Overlap windows** — identify the few hours of overlap and use them for the highest-value sync (decisions, design reviews), not status.
- **Documentation as a habit** — anyone joining a thread late should be able to catch up without a meeting.
- **Be considerate of working hours** — don't expect immediate replies, batch your questions.
- **Build relationships intentionally** — video calls when possible, even short ones; cultural awareness; remembering that text loses tone.

If you have a real example, that's gold. If not, frame it as how you'd approach it based on principles you've already practiced.

---

### Q10.3 — Tell me about a time you had to learn something fast.

The JD explicitly lists *"strong ability to learn fast"*. Prepare a story.

**What makes a good answer:**

- Concrete topic you didn't know (a tool, a domain, a methodology)
- Why you needed to learn it (real deadline, real stakes)
- How you broke it down (courses, docs, mentors, hands-on practice)
- How you applied it before being "ready" — demonstrating action under uncertainty
- The outcome
- What you took from it — a learning approach you've used since

---

### Q10.4 — Tell me about a difficult stakeholder.

Avoid blaming the stakeholder. Frame it as a communication or alignment challenge.

**Pattern:**

- The stakeholder had legitimate concerns / pressure / context I didn't initially understand
- I [listened, asked questions, sought to understand their constraints]
- I adjusted my approach by [specific change]
- We landed on [outcome]
- What I learned: [insight about working with that personality type / pressure]

---

### Q10.5 — Why HAVI? Why this role?

**Genuine, specific answer:**

> "Three reasons. First, the role itself sits exactly where I want to be — the bridge between business and technical, with real ownership of data engineering decisions and not just requirements collection. The 'gatekeeper' framing in the JD resonates with how I think about quality. Second, HAVI is established (50+ years, McDonald's-grade scale) but the KL TechHUB is new — being an early hire means more influence over how things get set up, which is rare. Third, the supply chain planning domain is meaty: temperature-controlled logistics, 30+ markets, the move into healthcare. There's complexity to grow into. From my side, what I bring is [your specific top 2-3 strengths that match the JD]."

---

### Q10.6 — Where do you see yourself in 3-5 years?

Frame it around capability growth, not titles:

> "I'd like to deepen my expertise in supply chain solution architecture — moving from analyst to owning the design of larger solution components or end-to-end platform areas. In a TechHUB that's still scaling, I'd expect there to be opportunities to mentor newer analysts, lead more complex initiatives, and develop the architecture knowledge that would eventually take me into a Solution Owner / Architect track. I'm not looking to leave the technical-functional space — that's where I'm energized."

---

## 11. Curveballs & "Tell Me About a Time"

### Q11.1 — What's the worst technical decision you've seen, and what did you learn?

A real, specific example — not a generic "I've seen bad code." Tie it to a principle you now hold. ("Since then, I always check X before approving Y.")

---

### Q11.2 — Describe a project that failed or didn't go as planned.

**Don't dodge this with a fake answer.** A real project where you can speak candidly about what went wrong shows maturity. Focus on: what you'd do differently, what systemic factors contributed (not just blame), what you took from it.

---

### Q11.3 — You don't know the answer to a technical question I just asked. Now what?

**Live demo of how you handle it:**

> "I don't know that specifically. Here's what I do know that's related: [adjacent concept]. My guess at how it works based on that would be [reasoning], but I'd verify by [specific source — official docs, a teammate, a quick test] before relying on it. Is that something I'd be expected to ramp on quickly?"

Showing the *process* of handling not-knowing is sometimes more important than the answer itself — especially for a role where they explicitly value learning ability.

---

### Q11.4 — Do you have any questions for us?

**Always have 3-5 ready. Good ones for this role:**

- How established is the KL TechHUB right now — team size, who's already in place, growth roadmap?
- How does the KL team interface with the GPA organization and the existing Krakow Control Tower?
- What does the current Supply Chain Planning solution landscape look like — which platforms, how far along is the Azure migration?
- What's the in-house vs vendor delivery split, and who are the main 3rd-party partners I'd be working with?
- What does success look like for this role in the first 6 and 12 months?
- What's the biggest pain point or challenge this hire is meant to address?
- How does the team approach knowledge sharing across time zones?
- What's the team's relationship like with the business stakeholders today?

**Avoid:** anything you could have Googled (basic company info), anything about salary/benefits in round 1, anything that signals you're not ready for the role.

---

## Final Pre-Interview Checklist

- [ ] Re-read the JD once more, highlight 5 phrases you want to echo back
- [ ] Prepare 3-4 STAR stories that flex across multiple question types
- [ ] Be able to read and explain at least one stored procedure out loud
- [ ] Know your "why HAVI / why this role" answer cold
- [ ] Have 5 questions written down to ask them
- [ ] Test your video/audio setup 15 minutes before
- [ ] Have the JD, your resume, and this doc open in tabs
- [ ] Water nearby. Deep breath. You've prepared.

**One core principle to carry in:** When stuck, *think out loud*. Interviewers want to see your reasoning, not just hear an answer. "Let me think about that — my first instinct is X, but I want to consider Y..." is a stronger response than a confident but shallow answer.

Good luck.
