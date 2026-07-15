

Hi, my name's Azlie — but you can call me Lee for short.

Right now I'm working as a Data and AI Automation Engineer at EPOS — it's a fintech company specializing in merchant payment solutions like POS terminals, tap-to-phone, and QR payments. 
I sit within the sales deparmtnets, where I design end to end data solutions, building  ETL pipelines, design data warehouses, develop custom automation workflows, and create Power BI dashboards to support key decicion making in revenue generation. 

The most significant project I've led here is architecting and migrating our Singapore merchant data infrastructure from GCP to Alibaba Cloud. building mecrhant datawarehouse to support our sales team, 
which have led to a 15% sales increase and manage to automate 100% of the market research team workflow. 


Before EPOS, I was at BASF's APAC Supply Chain Nerve Center here in KL — It's a shared service center supporting BASF's global supply chain, and I worked specifically on supply chain data. 

there i was involved a number of use cases, mainly optimizing their global maritime carrier performance dashboard, and redesigned their global rebooking shipment pipeline

Avg Lead Time
Delay %
Cost
Damage %
Shipment Volume

tech stack, 

here i was involved in building end-to-end ETL pipelines in PySpark on Azure Databricks, ADF and refined DAX in Power BI, 

Outside of work I'm pretty active in the hackathon scene — most recently I placed first runner-up in the AWS Great AI Hackathon 2025





=========================
# TECHNICAL 
=========================




# 2. Data Migration Projects

    araDB/PostgreSQL
    - Use data warehouseing pipeline archite
    - Led EPOS's end-to-end database migration from GCP to Alibaba Cloud for Singapore market data
    - building a centralized Data Warehouse on Apscture 
    - Used Kubernetes clusters to execute processing on VMs, distributing the load across containers to handle millions of rows and optimize load time

    - Implemented incremental loading with watermark tracking — pipeline only picks up new or changed records each run instead of full reloads, enabling safe batch migration without downtime
    - Built in idempotency — any failed batch could be safely rerun without producing duplicates
    - Created a source-to-target data mapping document with transformation rules for every field from GCP schema to ApsaraDB schema
    - Applied schema validation checks at ingestion to catch schema drift — if a source column changed type, got renamed, or went missing, the pipeline flags it before loading rather than silently corrupting downstream tables

    - Result: 80% improvement in data accessibility and operational efficiency, downstream Power BI dashboards switched over seamlessly
    
    performance and cost 
    - incremental load
    - data mapping 

# 3. Data Modelling 

    Star Schema 
    ------------------------------

    - Objective: Optimize for fast query performance and simplicity — analysts and BI tools can get answers with minimal joins
    - What it is: One central fact table (metrics like sales amount, shipment count) surrounded by dimension tables (product, date, location, customer) — all dimensions join directly to the fact table, one level deep
    - Benefits: Fewer joins = faster queries, easy for business users to understand, Power BI and Tableau work best with this structure, straightforward to build and maintain
    - Shortcomings: Data redundancy — country, region, category repeated across thousands of rows in dimension tables, slightly higher storage cost, risk of data inconsistency if dimension data is updated in one place but not another

    
    Example: fact_sales joins directly to dim_product which contains product_name, category, subcategory, brand all in one table — one join gives you everything about the product

    Snowflake Schema 
    ------------------------------

    - Objective: Optimize for data integrity and storage efficiency — eliminate redundancy by storing each attribute only once in its own table
    - What it is: Same as star but dimension tables are further normalized into sub-tables — instead of one flat dimension, you get a chain of related tables branching outward like a snowflake
    - Benefits: No repeated data, lower storage cost, easier to maintain dimension consistency — update a category name in one place and it propagates everywhere, better suited for very large or deeply hierarchical dimensions
    - Shortcomings: More joins = slower queries, harder for business users and BI tools to navigate, more complex to build and document, query optimization becomes more important

    Example: fact_sales → dim_product (just product_name) → dim_category → dim_subcategory → dim_brand — four joins just to get the full product context versus one join in star

# 4. Dahsboard Performance  

1. Star schema modelling, 
2. minimizing DAX complexity with variables, 
3. limiting visuals per page,
4. using incremental refresh. 
5. For security I implement dynamic RLS using a mapping table with USERPRINCIPALNAME() — one role handles all users, and I just maintain the mapping table instead of creating a new role for every team or region."

# 5. Data Integration 

1. integrating multiple sources of data 

# 6. Row-Level Security (RLS) 

1. Controls which rows of data each user can see in the same report
2. Sales manager for Singapore only sees Singapore data, Malaysia manager only sees Malaysia data
3. Same dashboard, same report — different data depending on who's logged in
4. publish on powerbi service - in a workspace
5. I build the role and DAX filter in Desktop, publish to Service, then assign users to the role in the dataset security settings — from there Power BI handles the filtering automatically based on who's logged in.

# 7. Optimizing slow running query 

1. Add indexes on columns used in WHERE, JOIN, and ORDER BY

2. Avoid full table scans — don't wrap columns in functions, avoid SELECT *, avoid leading wildcards (LIKE '%value')

3. Rewrite inefficient patterns — replace subqueries with JOINs, add LIMIT on large results, avoid N+1 queries

# 8. A query is returning duplicate rows. How do you debug it?

1. confirmes the duplication by `SELECT col1, col2, ..., COUNT(*) FROM ... GROUP BY ... HAVING COUNT(*) > 1`

# 9. A daily batch file from a 3rd-party arrives but is half-empty one morning. The downstream forecast is now wrong. How do you handle it?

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

# 10. pipeline fail 

1. logs 
2. isolvate the problem in which stage 
3. usually, nulls, schema changes, api failure, timeout 
4. apply the fix 


=========================
# BUSINESS  
=========================

# 1. how would you describe *technical finding* to non technical stakeholder

- what - finding
- why -  problem
- how - track metrics

- sales for older companies not doing well as oppose to mid to new business. 
- because older companie have more mature digital solutions 
- news dont, so i would build a simple clustered column chart 
- explain the findings, 
- solution targetting the issue 
- metrics 

# 2. Translated a complex business requirement into a technical solution.

- what 
- why 
- how
  
    - one main example is building a merchant scoring for leads targetting. 
    - defining the problems, objective and success criteria. 
    - explain a solution using simple words without jargons, how, why and impact 


1. The hardest part was defining what a 'good lead' actually meant in data terms. 

2. The sales team had intuition — 'I know a good lead when I see it' — but that's not something you can code. 

3. I had to sit with them, break it down into measurable attributes — active registration status, sub-industry match, company size range, geographic fit — and then weight those into a scoring model. 

4. The technical pipeline was straightforward once the business logic was clear. The translation work was the real challenge."

# 3. Deal with messy dataset, and what is the result? 

1. problem - messy data for sales team
2. solution - data warehouse 
3. impact - 15% increase 

# 4. describe analysis on a vague goal 
 
1. define north star metrics - interview the stakholders what success is 
2. translate into a technical solution 

- outbound mailer data 
- no translation 
- marketing want more lead, 
- define north star 
- traking physical mail using unique qr codes or promo codes. 

# 5. change direction on a data project based on the data. 

- prioritizing market researchers data source 

1. analyse the data 
2. build a dashboard
3. explain the management 
4. have a clear result and build a sop 
5. implement to the team, able to achieve x increase 

# 6. mistake in my analysis that is wrong. 

- telesales team meeting calculations

1. inflated number 
2. flag to the management 
3. build guard rails 
 


# 3. What's the worst technical decision you've seen, and what did you learn?

    "The worst decision I've seen was 'just store everything and figure out the structure later' — because later never comes. At EPOS, data was scattered across GCP with no mapping, no documentation, no single source of truth. Numbers never matched, nobody trusted the reports. I used the cloud migration as the opportunity to redesign it properly — centralized warehouse, Medallion architecture, proper data mapping and validation. The lesson I carry now: even a minimal architecture upfront saves months of pain later. I always push for structure before ingestion."


     - mistake in job 
     - ways to fix 

# 4.  Tell me about a time you faced a tight deadline. 

     -   I prioritize tasks using the 80/20 principle — I focus on the 20% of activities that deliver 80% of the results, tackling high-impact, high-value tasks first before moving to lower-priority work.

        defining KPI metrics that aligns with the business goal 
        analyzing datasets to asnwer business questions  
        analyzing trends and anomalies that would impact sales, cost, profit and customer 

        -In BASF, a dashboard deadline was moved up by 3 days. 

        - I prioritized critical KPIs first then 
        -  automated some data cleaning in Python, and delivered a functional dashboard on time. 
        - Later, I added the extra features after the launch.


# 5. conflicting situation, 

- acknowleding their concern 
- try to give a constrctive response and explain why the data is shown as such ? 
- how the data verified
- step by step walking through to the solution 


# 6. key discrepency 

- 

"A vendor delivers a solution that works but doesn't follow existing standards. How do you handle it?"

"At EPOS, when I inherited the GCP setup, there was no enforced standard — everyone built their own way, and that's exactly why the data was a mess and numbers never matched. When I redesigned on Alibaba Cloud, I documented the patterns — Medallion layering, naming conventions, how data moves between layers. If someone proposed a shortcut that bypassed Silver and loaded straight from Bronze to Gold, I'd push back — not because I'm rigid, but because I've seen firsthand what happens when you let standards slip. One shortcut becomes ten, and six months later nobody trusts the data."


SQL 

SELECT p.product_name, s.company_name, c.category_name
FROM products p
JOIN suppliers s ON s.supplier_id = p.Supplier_id
JOIN categories c On c.category_id = p.Category_id;



SELECT c.category_name, round(avg(p.unit_price),2) as average_unit_price
FROM products p
JOIN categories c On c.category_id = p.Category_id
GROUP BY c.category_name


select p.product 
from product p
join supplier s on p.id = s.id 
joim 




# QUESTIONS
==========================

1. what platforms, tech stack used? 
2. What's the biggest pain point or challenge this hire is meant to address?
3. What does success look like for this role in the first 6 and 12 months?
4. how many in a team? 
5. 


select a,b,c 
from order o 
join sales s on o.id = s.id 
