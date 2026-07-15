

========================================================================================
# 1. Biggest Challenge & Main Projects 
========================================================================================

# scneario: Active Merchant Data Warehouse to support sales team 

Business problem
-------------------------
1. what - expand merchant base 
2. why - to increase revenue 
2. how - give new merchant leads with merchant scoring

Technical problem 
-------------------------
1. what - Build active merchant data warehouse with merchant scoring
2. why - to haave quality leads 
3. how - build a pipeline to cleand and score merchants for quality leads


    - Designed and built an end-to-end ETL pipeline using Medallion architecture — Bronze, Silver, Gold layers
    - Used PolarDB as the staging zone before loading into the warehouse
    - Orchestrated with Apache Airflow, monitored centrally on Alibaba Cloud Log Service
    - Bronze layer: raw ingested data preserved as-is for auditability and replay capability
    - Silver layer: core data quality work — cleaning, normalization, standardization across sources

    - For data quality: applied schema validation on ingestion, null checks on required fields, range and format checks (e.g. valid business registration numbers, valid postal codes)
    
    - For data accuracy: ran reconciliation checks comparing row counts and key totals against source systems; cross-validated overlapping fields across ACRA, CRM, and scraped data to catch mismatches

    - For deduplication: used composite business keys (e.g. business registration number + entity name) to identify and merge duplicates across sources

    - For idempotency: every record tagged with a unique business key + ingestion timestamp; pipeline reruns use MERGE / UPSERT logic instead of inserts, so reprocessing the same batch produces the same end state without duplicates

    - Added quarantine tables for records that failed validation — reviewed separately instead of polluting Silver/Gold

    - Gold layer: business-ready data with transformations, enrichment, and merchant lead scoring logic applied
    Surfaced to the sales team via a Power BI dashboard with KPIs: merchants contacted, sales conversion by sub-industry, sales by region and planning area

    Result: contributed to a 20% increase in sales through higher-quality, better-targeted leads

    - Idempotency means if I rerun the same pipeline on the same data, existing rows get updated with new values, new rows get inserted, and nothing gets duplicated — the end state is identical whether I ran it 
    once or five times. I implement this using MERGE logic with unique business keys."

1. Medallion Pipeline vs data warehousing - 
    - clear separation for easier debug and improves dara quality 
    - idempotency - unique ID + ingestion stamp = 

2.  - silver layer enforces data quality and accuracy checks, no duplicates, 

3. - 
 
========================================================================================
# 2. how would you describe *technical finding* to non technical stakeholder
========================================================================================

# scenario: lead sales conversion, one factor is older companies have lesser conversion  

- what - finding
- why -  problem
- how - track metrics

- sales for older companies not doing well as oppose to mid to new business. 
- because older companie have more mature digital solutions 
- news dont, so i would build a simple clustered column chart 
- explain the findings, 
- solution targetting the issue 
- metrics 

========================================================================================
# 3. Translated a complex business requirement into a technical solution.
========================================================================================

# scenario: how can we categorize a good merchant  

- business problem
increase merchant base, how can we categorize good merchant to target? 

- solution
merchant scoring in our active mechant database for leads targetting 

- good merchant - sitting with the key sales manager 
- param for good merchant to target, business operating <5 yrs, f&b, retails, b2c customers, 
- ccreating a ML model to categories this merchant, using ML  
- track the KPI, such as leads coversion, sales made, connected calls, through PBI 

========================================================================================
# 4. Deal with messy dataset, and what is the result? 
========================================================================================

1. problem - messy data for sales team
2. solution - data warehouse 
3. impact - 15% increase 

========================================================================================
# 5. describe analysis on a vague goal 
========================================================================================

# scnario: outbound mail for marketing team.

1. define north star metrics - interview the stakholders what success is - merchant signup 
2. translate into a technical solution 

- outbound mailer data 
- no translation 
- marketing want more lead, 
- define north star 
- traking physical mail using unique qr codes or promo codes. 

========================================================================================
# 6. change direction on a data project based on the data. 
========================================================================================

- prioritizing market researchers data source 

1. analyse the data 
2. build a dashboard
3. explain the management 
4. have a clear result and build a sop 
5. implement to the team, able to achieve x increase 

========================================================================================
# 7. mistake in my analysis that is wrong. 
========================================================================================

- telesales team sales calculations

1. inflated number 
2. flag to the management 
3. build guard rails 
 

========================================================================================
# 8. What's the worst technical decision you've seen, and what did you learn?
========================================================================================

# scenario: 'just store everything and figure out the structure later' 
 
     - mistake in job 
     - ways to fix 

The worst decision I've seen was 'just store everything and figure out the structure later' — because later never comes. At EPOS, data was scattered across GCP with no mapping, no documentation, no single source of truth. Numbers never matched, nobody trusted the reports. I used the cloud migration as the opportunity to redesign it properly — centralized warehouse, Medallion architecture, proper data mapping and validation. The lesson I carry now: even a minimal architecture upfront saves months of pain later. I always push for structure before ingestion."


# 9.  Tell me about a time you faced a tight deadline. 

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


========================================================================================
# Case Study 
========================================================================================

========================================================================================
# 1. sudden spike in shipping delay 
========================================================================================

- analyze the shipping 
- identify the bottol neck, checking delays coming from a ports, carrier or customs 
- revenue at risk for those shipments 

========================================================================================
# 2. identify top 3 inefficinvy in supply chain and how to identify 
========================================================================================

- analyze total cost ownership, total cost to move product from point A to point B
- freight cost, wahrehouse storage, labour fees, customs, demurage fee 
- specifc high cost, shipping premiums, or demurage 
- route changes to save cost, predict demand saving cost from last min product shippment  

========================================================================================
# 3.huge spike in storage cost, holding too much product but running the best sellers 
========================================================================================

- A/B/C categories 
- A - hot item - high value & high sold items 
- B - mid value 
- C - low value 

- A items high value should be optimize for storage while lowering the low value items 
