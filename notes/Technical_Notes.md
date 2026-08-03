# 1. Standard end-to-end pipeline and dashboard setup

SAP + Execution Systems → Ingest (ADF / Fivetran / connector) → Unity Catalog (Bronze → Silver → Gold via notebooks/DLT) → Databricks SQL Warehouse → Power BI dashboard

# 2. Databricks: Workspace vs Catalog, Tables vs Volumes, folder structure

## 2.0 What the Lakehouse actually is

The **Lakehouse** is the whole architecture — not just Unity Catalog. Unity
Catalog is the governance layer inside it, not a synonym for it.

```
Databricks Lakehouse
│
├── Unity Catalog                 ← governance layer: organizes + secures data
│     ├── Catalog
│     │     ├── Schema
│     │     │     ├── Tables       ← structured, queried with SQL/PySpark
│     │     │     └── Views
│     │     └── Volumes            ← unstructured files (csv, images, pdf, json...)
│
└── Compute (Clusters / SQL Warehouses)
```

| | Tables | Volumes |
|---|---|---|
| Holds | Structured data | Files of any type |
| Access | Query with SQL/PySpark | Access files directly |
| Managed by | Delta Lake | Just storage — good for raw files, ML models, documents |

So: *"Lakehouse ≈ Unity Catalog's volumes and tables"* is close but not quite
right. More precisely — **the Lakehouse is the overall data platform; Unity
Catalog organizes and governs the data within it; the actual data sits in
tables (structured) and volumes (unstructured)**, both secured through Unity
Catalog, with compute (clusters/warehouses) as the separate piece that
processes it.

Practical answer to "where's my data in Databricks?": structured → **Tables**,
unstructured/raw files → **Volumes**. See 2.1/2.2 below for how those fit into
the Workspace/Catalog split and the Bronze/Silver/Gold layering.

## 2.1 Workspace vs Catalog

Two separate trees. Code never lives in the catalog; data never lives in the workspace.

| | **Workspace** | **Catalog (Unity Catalog)** |
|---|---|---|
| Holds | Code — notebooks, scripts, jobs | Data — tables, volumes |
| Structure | Folder tree, like a shared drive | Catalog → Schema → Tables/Volumes (flat, no sub-folders inside a schema) |
| Analogy | Where the clerk's instructions are written | The filing room the clerk works in |

A notebook in the Workspace reads a Volume and writes a Table — that's the only link between the two trees.

## 2.2 Tables vs Volumes (inside a schema)

| | **Table** | **Volume** |
|---|---|---|
| Purpose | Clean, structured data ready to query | Raw/arbitrary files landed before processing |
| Format | Delta (rows & columns, fixed schema) | Any file type — csv, xlsx, parquet, pdf, images |
| Queryable with SQL directly? | Yes | No — read the file with code first |
| Used for | Bronze/Silver/Gold data | Landing zone for source files before Bronze |

## 2.3 Best-practice catalog structure

**The question this answers:** you have many projects (supply chain, CRM, finance...) and 3 layers (bronze/silver/gold). Do schemas split by project, or by layer?

**Answer: by layer.** Why — permissions get granted per layer, not per project (e.g. "the ingest job can write Bronze, nobody else can" applies the same way no matter which project's data it is). So all projects' Bronze tables sit together in one `bronze` schema, all Silver tables in one `silver` schema, etc. You tell projects apart just by table name (`bronze.sap_orders` is supply chain, `bronze.crm_leads` is CRM — same schema, different table).

If you split schemas by project instead, you'd have to redo the same Bronze/Silver/Gold permission rules once per project — layer-based avoids that repetition.

**On top of that**, the catalog itself is usually split by **environment** (dev/staging/prod), not by project — same reasoning, one level up: an environment boundary applies the same way regardless of which project's data it is.

```
catalog: dev
 ├─ schema: bronze   → tables for ALL projects, dev copies (e.g. sap_orders, crm_leads)
 ├─ schema: silver
 └─ schema: gold

catalog: staging
 ├─ schema: bronze   → same projects, staging copies
 ├─ schema: silver
 └─ schema: gold

catalog: prod
 ├─ schema: bronze   → same projects, prod copies
 ├─ schema: silver
 └─ schema: gold
```

One catalog per environment; every project's tables live in all three, split only by which environment they're in. A single-project sandbox like this one just collapses that to one catalog (`havi_sandbox`) since there's no dev/staging/prod split to make.

**Real example — just the supply chain project, inside `prod`:**

```
catalog: prod
 ├─ schema: bronze
 │   ├─ volume: raw_files      ← landing zone for the raw parquet files
 │   ├─ table: sap_orders
 │   ├─ table: tms_shipments
 │   └─ table: dim_item
 ├─ schema: silver
 │   ├─ table: sap_orders      ← cleaned
 │   └─ table: dim_item        ← SCD2 resolved
 └─ schema: gold
     ├─ table: fact_delivery
     └─ table: dim_location
```

Every other project (CRM, finance...) would add its own tables into these same three schemas, named differently — but you don't need to picture that to understand supply chain's own layout above.

## 2.4 Best-practice workspace structure (multi-project)

Opposite split from the catalog: code organizes **per project** (each project owns its own bronze/silver/gold notebooks), while data organizes **per layer** (schemas shared across projects, per 2.3). That asymmetry is normal — don't try to make workspace mirror catalog 1:1.

```
Workspace/
 ├─ Repos/                     ← git-linked, real project code lives here
 │   ├─ project_a/             (own git repo)
 │   │   ├─ 01_bronze/
 │   │   ├─ 02_silver/
 │   │   ├─ 03_gold/
 │   │   └─ utils/             (shared helpers, e.g. DQ checks)
 │   └─ project_b/             (separate git repo, same internal layout)
 ├─ Shared/                    ← ad-hoc notebooks not tied to one project
 └─ Users/you@email.com/       ← personal scratch/exploration, not production
```

- `Repos` = production pipeline code, version-controlled, one git repo per project.
- `Shared` / `Users/...` = scratch space, not the real pipeline.
- Numbered prefixes (`01_`, `02_`, `03_`) keep run order obvious within a project.

## 2.5 One script builds a whole environment

Everything Unity Catalog manages is SQL DDL — one script can create the whole
environment: catalog, schemas, volumes, tables, views, grants
(`CREATE CATALOG`, `CREATE SCHEMA`, `CREATE VOLUME`, `CREATE TABLE`, `GRANT`...).

Parameterize the catalog name (a SQL widget, or `dbutils.widgets` in Python)
so the same script builds any environment — run it once per catalog
(`havi_sandbox_stg`, then again for `havi_sandbox_prod`) instead of writing
one script per environment.

No literal folder nesting inside a schema, though — a schema is a flat list
of tables/views/volumes/functions. The only real folder structure is
*inside* a volume, which is actual file storage (can have subdirectories,
e.g. `/Volumes/catalog/schema/raw_files/whatever.parquet`).

## 2.6 SQL Warehouse = query engine, not storage

When Power BI queries a Gold table, the **SQL Warehouse** is what runs that query — it fetches/computes the result from the table and hands it back. It never holds the data itself. Turn it off and the data is untouched; you just can't query it until it's back on. Same idea as compute vs storage anywhere else — you can scale, pause, or restart the engine independently of the data it reads.

## 2.7 Recap of the whole path

Raw files → Volume (Catalog) ← notebook in Workspace reads it → writes Table (Catalog, Bronze schema) → Silver/Gold notebooks build on top → SQL Warehouse (compute, not storage) serves the Gold tables to Power BI.

## 2.8 Seeing an existing catalog's setup (e.g. as a new hire)

| Setup was... | How to see it |
|---|---|
| Version-controlled SQL script (like `00_setup.sql`, in a git Repo) | Just read the file — that's the actual doc, best practice |
| Clicked together manually in Catalog Explorer | No stored script exists — reverse-engineer with `DESCRIBE CATALOG/SCHEMA EXTENDED`, `SHOW GRANTS ON CATALOG x`, `SHOW CREATE TABLE`, or query `information_schema` |

## 2.9 Genie vs Databricks Assistant

| | **Genie** | **Databricks Assistant** |
|---|---|---|
| Lives in | A Genie Space (its own UI) | Inline in notebooks/SQL editor |
| Input | Natural language question | Code, DDL, error messages |
| Output | Answers about the *data* (e.g. "what was OTIF last week?") → runs SQL for you | Helps *write/explain/fix code* |
| Audience | Business users, no SQL needed | Engineers/analysts writing the pipeline |

Genie = ask questions about the business data. Assistant = coding helper for
building/understanding the pipeline itself. Genie is not for explaining
catalog/schema DDL structure — for that, paste the introspection query
output (2.8) into Assistant.

## 2.10 Fastest way to understand an unfamiliar catalog

The SQL editor doubles as a discovery tool — no need to click through Catalog
Explorer one schema at a time.

| Want to know | Query |
|---|---|
| What schemas exist | `SHOW SCHEMAS IN catalog_name;` |
| What tables exist | `SHOW TABLES IN catalog_name.schema_name;` |
| One table's structure/columns | `DESCRIBE TABLE catalog.schema.table;` |
| Every table's columns at once (fastest overview) | `SELECT * FROM catalog_name.information_schema.columns;` |
| Who can access what | `SHOW GRANTS ON CATALOG/SCHEMA/TABLE ...;` |

Recommended order for a brand-new catalog: `information_schema.columns` first
(one query, whole catalog's shape — every table and column in one result set)
→ `DESCRIBE TABLE EXTENDED` on anything that looks like a fact/dimension you'll
actually query → `SHOW GRANTS` only if you hit a permission error.

**Caveat — table relations aren't free.** Unity Catalog doesn't auto-infer
foreign keys from the data. Joins are only as documented as someone made them:
either informational PK/FK constraints someone explicitly declared
(`ALTER TABLE ... ADD CONSTRAINT ... FOREIGN KEY ...` — informational only,
not enforced at write time), or plain tribal knowledge/docs on which columns
join to which. If no constraints were declared, you infer join keys the same
way you would in this sandbox: read column names across tables, then confirm
with whoever owns the data (or ask Databricks Assistant/Genie once you already
have candidate column names — see 2.9).

# 3. Power BI RLS vs Databricks RLS

## 3.1 The one-line rule

Whoever runs the refresh determines what data is baked into the report. Every viewer sees that same baked copy — regardless of their own Databricks permissions.

## 3.2 Import mode vs. DirectQuery mode

| Mode | What happens | Analogy |
|---|---|---|
| **Import** | Power BI copies the data out of Databricks once, at refresh time, and stores it inside the report | A photo — fast, but frozen until the next refresh |
| **DirectQuery** | Power BI stores nothing; every click sends a live query to Databricks and gets fresh results back | A live video feed |

## 3.3 Why the mode matters for row-level security

- Databricks RLS filters rows based on whoever is running the query at that moment
- **Import mode:** the query runs once — as whoever published/refreshed the report. That result gets cached, so every viewer after that sees the same frozen copy, regardless of their own Databricks permissions. Import mode breaks per-user security unless Power BI's own RLS is added on top
- **DirectQuery mode:** each viewer's click sends a fresh query to Databricks *as themselves*, so Databricks applies their row filter live, every time — each person automatically sees their own slice

## 3.4 Practical takeaway

| Goal | Method |
|---|---|
| Each viewer sees only their own data | Power BI Service + Entra login + DirectQuery + SSO |
| Everyone sees the same fixed slice (whoever refreshed it) | Import mode, shared/admin refresh |
| Public, no login | Publish to web — no RLS possible, everyone sees identical data. Only for non-sensitive data |

## 3.5 Caveat

DirectQuery is just the pipe — it only enforces per-user security if the viewer's real identity actually flows through to Databricks (SSO / identity pass-through). Without that set up, DirectQuery alone doesn't guarantee per-user results.

## 3.6 Connecting Power BI to a Databricks Gold layer

What you need from Databricks before opening Power BI:

| From | Where to find it |
|---|---|
| Server hostname + HTTP path | SQL Warehouses → click your warehouse → **Connection details** tab |
| Personal Access Token | Profile icon → Settings → Developer → Access tokens → Generate new token (copy immediately, shown once) |

In Power BI Desktop: **Get Data → Databricks** → paste hostname + HTTP path →
connectivity mode **Import** (dataset's small, no need for DirectQuery) →
auth method **Personal Access Token** → paste it → in the navigator, expand
into the **gold** schema only and select those tables → Load. Never connect
directly to bronze/silver.

Then build relationships in Model view: each fact table's foreign key
(`item_code`, `loc_code`/`ship_to_loc`, `date_key`, etc.) → the matching
dimension table's key.

## 3.7 Charts that need DAX vs charts that don't

Anything that's a straight **sum/average/count of one column** needs no DAX
at all — just drag the field into a visual and Power BI aggregates it
automatically (default is Sum for numeric columns; changeable to Average/
Count/etc. in the field well). Examples: total cases ordered by item, waste
by item, average cost-per-case by item (if the ratio column was already
computed in Gold, like `fact_cost_to_serve.cost_per_case_myr`).

Anything that's a **ratio computed across rows at query time** — fill rate,
OTIF %, waste % — needs a DAX measure, because dividing two sums isn't the
same as summing a column of pre-divided values (summing per-row percentages
gives the wrong answer once you group/filter). Pattern:

```
Case Fill Rate = DIVIDE(SUM(fact_delivery[qty_cases_confirmed]), SUM(fact_delivery[qty_cases_ordered]))
```

`DIVIDE()` instead of `/` — it returns blank instead of erroring on
divide-by-zero, which matters here (e.g. an item with zero cases ordered
in a filtered view).

## 3.8 Why a shared dim_date (or any shared dimension) matters

Fact tables never relate directly to each other in a star schema — they only
connect **through** a shared dimension table. This has a real consequence for
interactivity, not just modeling tidiness:

- A slicer built on `dim_date[date_key]` filters **every** visual from
  **every** fact table that relates to `dim_date` — one control, whole
  dashboard in sync.
- A slicer (or axis) built directly on one fact's own date column (e.g.
  `fact_delivery[order_date]`) only filters visuals built from that same
  fact table. A chart from `fact_sourcing[po_date]` won't react at all —
  there's no relationship path between the two fact tables to propagate
  through.

Same logic applies to click-to-cross-highlight, not just slicers: Power BI
can only propagate a selection along an existing relationship path. No shared
dimension = no path = the other chart just sits there.

Practical rule: always build slicers/axes on the dimension table's column
(`dim_date`, `dim_item`, `dim_location`), never on a fact table's own copy of
that same information — even when the two would render identical numbers for
a single chart in isolation.

# 4. Building a production pipeline end-to-end (senior DE approach)

## 4.1 The 11-step flow

| # | Step | What happens |
|---|---|---|
| 1 | Design & planning | Define requirements, sources, SLAs, data model; pick medallion (bronze/silver/gold) |
| 2 | Infrastructure | Unity Catalog: catalog → schemas; volumes for files; service principals/permissions |
| 3 | Ingestion (Bronze) | Auto Loader / Ingestion Pipelines for streaming/incremental loads; raw Delta + audit cols (`_ingestion_timestamp`, `_source_file`) |
| 4 | Transform (Silver) | Clean, dedupe, validate, type-cast, standardize; data quality constraints/expectations |
| 5 | Business layer (Gold) | Fact/dim tables for BI; Liquid Clustering / ZORDER for query performance |
| 6 | Orchestration | Lakeflow Declarative Pipelines (auto dependency resolution) or Jobs with task dependencies; schedule/trigger |
| 7 | Data quality & testing | Expectations/constraints in pipeline defs; validation notebooks; row count/null/referential checks |
| 8 | Monitoring & alerts | Job/pipeline alerts (email/Slack); DQ metrics dashboards; log runs to system tables |
| 9 | Power BI integration | SQL Warehouse connection; DirectQuery (live) or Import (scheduled refresh); only expose Gold |
| 10 | Documentation & governance | Table/column comments in UC; tag PII/sensitivity; document logic + schedules + dependencies |
| 11 | CI/CD | Databricks Asset Bundles (DABs) for version control; git-integrated notebooks/pipelines; dev → staging → prod |

**Power BI connection steps:** SQL Warehouses → create/start warehouse → copy server hostname + HTTP path → Power BI Desktop → Get Data → Databricks → enter credentials → query Gold tables → Publish → schedule refresh (Import) or DirectQuery. See 3.6 for the full walkthrough.

**Key principle:** Bronze = raw, Silver = cleaned, Gold = business-ready for Power BI.

## 4.2 Ingestion Pipelines vs Lakeflow Declarative Pipelines (ETL) vs Jobs

All three can be replaced by "notebook + `dbutils` + Jobs" — and many teams do exactly that for simple cases. The specialized tools exist to avoid *manually building* things a production pipeline eventually needs: checkpointing, dedup, dependency ordering, schema-change handling, retry-from-failure.

| Tool | Use for | What it saves you from building yourself |
|---|---|---|
| **Ingestion Pipelines** (Auto Loader etc.) | Getting data FROM external systems (Kafka, Kinesis, S3, Event Hubs) into Bronze | Manual checkpointing (tracking which files/records already processed), schema inference on source changes, exactly-once delivery, backpressure/retry handling |
| **Lakeflow Declarative Pipelines** (DLT) | Bronze → Silver → Gold transforms, especially with data quality needs | Manual dependency ordering between notebooks, incremental-only processing (`CREATE STREAMING TABLE`), built-in `CONSTRAINT ... EXPECT` data quality, auto-retry from checkpoint, lineage visualization, SCD Type 2 via `APPLY CHANGES INTO` |
| **Jobs** | General-purpose scheduling of any notebook/script/SQL | Cron scheduling, multi-task dependency graphs, cluster auto-start/stop, retries, alerts, parameter passing between tasks |

**When plain notebooks + Jobs is genuinely fine (don't over-engineer):**
- Simple, one-time or daily transformations
- ML training pipelines (not data ingestion)
- Ad-hoc analysis, small datasets where reprocessing everything is cheap
- Source schema never changes, and only need yesterday's data (no historical catch-up)

**When to reach for the specialized tools instead:**
- Streaming/incremental data where you can't afford to reprocess everything
- Data quality is critical (finance, healthcare, regulated reporting)
- Complex dependency chains (10+ notebooks chained together)
- Source schema changes over time (APIs, external files)

**Practical adoption path:** start with notebooks + Jobs. Adopt Ingestion Pipelines / Lakeflow Declarative Pipelines only once you actually hit the pain (duplicate data from re-runs, manual checkpointing, dependency-ordering bugs, DQ failures slipping through) — many senior engineers keep simpler pipelines on notebooks + Jobs indefinitely.
