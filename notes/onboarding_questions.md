# Onboarding Questions

Things to understand early.

## 1. Understand what physically moves

What products, from where, to whom, how often. If you can visit a distribution centre, do it. Everything else makes sense after you've seen a pallet.

## 2. Learn the KPI definitions — their versions

OTIF means something specific at HAVI. Is a partial delivery a fail? Is late-but-complete a fail? Get the exact definitions before you build anything, or your first report will be wrong.

## 3. Then master data

Now the item and location codes mean something to you, because you've seen the physical thing they describe.

## 4. Then where the data lives

Which system, which table, what's in the warehouse vs what you'd have to request.

## 5. Getting up to speed on company Databricks (fast)

**Question:** Once I have access, how do I quickly understand the company's data — like a senior would?

**1. Ask Genie your questions in plain English**
Genie is a chat tool inside Databricks. Point it at your team's data area and just ask normal questions instead of writing code.
Example: "What are the main tables here?" or "How do the customers table and orders table connect?" It reads the data's labels and samples and explains it back to you in minutes.

**2. Look at where data comes from before studying it (lineage)**
"Lineage" is just a map showing what data feeds into what — like a family tree for tables. Look at this first so you know which tables are the real source and which are leftovers nobody uses.
Example: You see that a "sales_summary" table is built from a "raw_transactions" table. Now you know raw_transactions is the trustworthy origin.

**3. Find the few tables that everything else connects to**
Most companies really run on just 3–5 important tables. Find those and ignore the hundreds of minor ones.
Example: If almost every report uses the "customers," "orders," and "products" tables, those three are the core of the business. Learn those first.

**4. Take a quick peek inside the important tables**
Just look at a sample of the actual data to understand what's really in there — the labels don't always tell the full story.
Example: Pull up the first 10 rows of the "orders" table to see what each column actually contains and whether anything looks empty or odd.

**5. Copy how other people already use the data**
Don't figure everything out alone. Look at reports, dashboards, and saved queries your teammates already built, and reuse their patterns.
Example: You find a dashboard that already joins "customers" and "orders" correctly — copy that approach instead of guessing.

**The senior mindset in one line:** Don't try to understand everything. Find the few tables the business actually runs on, use Genie and the data map (lineage) to understand them, and learn by copying real examples rather than staring at a giant list of tables.

**Quick tip:** If Genie is turned on, it's the fastest place to start — but focus it on just one data area at a time, or its answers get too vague to be useful.



=================

additiona notes 

1) role clarity and scope
2) success for 90 days 
3) whats use cases would fall under my scope and whats the major pain poitns  (REPHRAPSE WHY)
4) subject matter experts i can refer to
5) tools and access i need to get 
6) how does the updates and time zone works 
7) 



4) common roadblocks when pushing to prod (user adoption, techstack) 
5) best solution analyst i can refer to 