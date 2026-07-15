# Business Scenarios

## Overview

Reading definitions is different from spotting a problem when it lands on you at 8:45 AM with an operations director asking "what happened, and what are we doing about it?" This file is a set of realistic, detailed case studies — the kind of situations a Solution Analyst at a HAVI-style QSR/FMCG distribution company actually runs into. Use it two ways: as interview prep (many "tell me about a time" questions map onto scenarios like these), and as a reference when you're working through a live issue and want to see how a similar problem was solved elsewhere.

Each scenario follows the same shape: the situation as it first looked, the business impact, what the root cause turned out to be, what the Solution Analyst did, which systems were involved, how it was resolved, and the lesson to carry forward.

## Scenario: Promotional Demand Spike Causes Multi-DC Stockouts

**Situation.** A national QSR chain launches a limited-time spicy chicken sandwich with heavy TV and social media ads. Demand planning built a forecast assuming a 20% lift over normal chicken sandwich sales, based on a past limited-time item. Actual week-one sales come in 65% above normal — the ad campaign worked far better than expected. By day four, twelve DCs report they've run out of the specialty bun and the sandwich's sauce packet.

**Business Impact.** About 180 restaurants across three regions have to pull the sandwich from their menu boards during the second week of a heavily advertised launch — a visible, brand-damaging failure at the worst possible time. Franchisees are upset, and the customer's marketing team wants to know why supply chain "couldn't keep up with a promotion we told you about three months ago."

**Root Cause / Analysis.** The lift assumption was based on a past item launched in a different season with much less ad spend — not a fair comparison. Also, the safety stock rule for new/limited-time items didn't add any buffer for forecast error — the system treated the 20% lift as a fixed number instead of a range with real upside risk. On top of that, the bun supplier's lead time was 5 days, and nobody had pre-built any extra stock before launch, assuming the forecast was solid enough not to need it.

**Solution Analyst's Role.** Pulled sales data by DC and day to measure actual demand against the forecast, and worked with demand planning to find better comparison items for next time. Worked with inventory management to build a new safety stock rule for new/limited-time items: a wider buffer (not just one fixed number) for the first four weeks of any launch, sized to cover the supplier's lead time. Built a Power BI early-warning view that flags any new item trending well above forecast within the first 72 hours, so a bad forecast gets caught fast instead of showing up as a stockout later.

**Systems Involved.** Demand planning platform (forecast and comparisons), SAP IBP/inventory policy engine (safety stock rule), Manhattan WMS (DC stock and pick data), Power BI (early-warning dashboard).

**Outcome/Resolution.** Rush air freight and moving stock from lower-selling DCs fixed the supply gap within about ten days, at a much higher shipping cost than normal. The new safety stock rule and early-warning dashboard were rolled out before the next big launch, which came in 35% over forecast and stayed in stock the whole time.

**Lessons Learned.** A single forecast number is risky for any item with little sales history — build in a range, not just one guess, especially for promotional items. Catching a problem on day 2-3 is far cheaper than catching it on day 10 after a stockout. Picking the right comparison item for a new product forecast deserves as much care as the math itself.

## Scenario: Supplier Quality Failure Triggers a Multi-Region Substitution Scramble

**Situation.** A key protein supplier's plant fails a routine food safety audit and is put on hold right away, pending a fix. This supplier makes about 60% of a specific chicken patty item across the network.

**Business Impact.** Three regional DCs are within four days of running out of the item, with no full-volume backup source ready. Restaurants risk running out of a top-five menu item unless supply gets rerouted fast.

**Root Cause / Analysis.** The supplier had a gap in one line's cleaning procedure — not a plant-wide failure — but food safety policy requires holding the whole plant until the fix is checked and approved. The deeper supply chain issue: the network's supply plan had never modeled what happens if this supplier dropped to zero. A backup supplier existed on paper (as required by policy) but had never actually shipped more than 15% of network volume, so nobody knew its real capacity.

**Solution Analyst's Role.** Worked with supply planning to re-run the allocation model assuming zero supply from the affected supplier, to see which DCs/regions would run short first. Pulled the backup supplier's real capacity and lead times to build a realistic ramp-up plan (a backup can't jump to 100% overnight). Built a report showing which DCs had extra stock that could be moved to protect the shortest ones, and worked with transport planning to schedule emergency DC-to-DC transfers.

**Systems Involved.** Supply planning/allocation engine (o9 or Kinaxis), supplier master data (contract volumes, lead times), TMS (DC-to-DC transfer routing), quality/food safety hold tracking system.

**Outcome/Resolution.** DC-to-DC transfers and a faster ramp-up from the backup supplier avoided stockouts everywhere except two DCs, which used a slightly different patty size with advance notice to restaurants. The affected supplier passed its review and returned to full volume after eleven days.

**Lessons Learned.** A "backup supplier" on paper isn't the same as a tested one — dual-sourcing needs real surge tests, not just a contract. Supply models should be regularly tested against "what if this source drops to zero" for every item with only one main supplier, not just discovered during a real crisis.

## Scenario: Restaurant Chain Expansion Forces a Distribution Network Redesign

**Situation.** A QSR customer announces a big three-year expansion into a new region with no existing DC coverage — 150 new restaurants planned, none within reasonable drive time of the current network.

**Business Impact.** Without a plan, new restaurants in this region would need service from DCs over 400 miles away, breaking both the delivery-frequency standard and the cold chain time limits for frozen product.

**Root Cause / Analysis.** This isn't a failure to fix — it's a forward-looking network design problem. The team modeled several options: a brand-new DC sized for the full expansion, a smaller cross-dock fed by an existing DC, or a third-party logistics (3PL) partner to bridge the gap while volume builds up.

**Solution Analyst's Role.** Supported the network design work by pulling and checking the data the modeling tool needed: projected restaurant counts and opening dates by sub-region, expected order size per restaurant (based on similar existing markets), and current DC capacity that might free up to help. Built a phased view showing which option worked best at each stage of the three-year ramp-up (a 3PL bridge in year one, moving to a dedicated cross-dock in year two, maybe a full DC by year three). Worked with master data teams to set up the new location codes (region, DC, route, delivery zone) well before go-live, so the first shipments wouldn't be blocked by missing setup.

**Systems Involved.** Network design/modeling tool, master data management system (new location setup), TMS (route planning for the new region), ERP (customer/location records).

**Outcome/Resolution.** The business chose a phased approach: a 3PL-run cross-dock for the first 18 months while restaurant density grew, then a switch to a company-run regional DC once volume made sense. Master data and system setup were done two months before the first restaurant opened, avoiding the common problem of new stores opening before the systems can even take their orders.

**Lessons Learned.** Network design should be phased to match real growth, not built for the end-state on day one — that ties up money in unused capacity too early. Master data setup time is almost always underestimated in expansion plans; it needs to be tracked as a critical step, not an afterthought.

## Scenario: Cold Chain Temperature Excursion During Transit

**Situation.** A driver delivering frozen product to several restaurants has a refrigeration unit fail mid-route. The temperature logger shows the product was above the required frozen level for about three hours before anyone caught it at the next stop.

**Business Impact.** Every case on that trailer is now a possible food safety risk. Some restaurants already received and stored product from earlier stops before the failure was found, so it's unclear exactly which product, at which stops, was actually affected.

**Root Cause / Analysis.** The refrigeration unit had a mechanical failure — not a systems problem by itself — but the real question was: how fast could the business figure out exactly which cases, at which restaurants, were exposed, and for how long? The temperature data existed, but it took the quality team hours to manually match which pallets were on that trailer and which stops already got deliveries, because the temperature logger and the delivery route data lived in two separate systems that weren't linked.

**Solution Analyst's Role.** After the immediate issue was handled (working with quality to find and quarantine affected product), was assigned to build a faster way to respond: linking the trailer's temperature data to the delivery route data, so next time the system could instantly show which product and which stops were exposed — cutting the manual work from hours to minutes. Also worked with transport to set up a real-time temperature alert (instead of only checking logs after the trip), so a failure could trigger action mid-route.

**Systems Involved.** Cold chain temperature monitoring/telematics system, TMS (route and delivery data), WMS (lot/batch tracking), quality management system (holds and decisions).

**Outcome/Resolution.** Affected product was identified, and restaurants that got possibly bad product were told to hold and throw it out per food safety rules, with replacement product rushed same-day. The real-time alert was tested on part of the fleet and, six months later, caught a similar issue within twenty minutes — before any deliveries were affected.

**Lessons Learned.** How fast you respond after an incident depends on whether your systems are already linked before it happens — trying to match temperature logs and delivery data by hand during a live food safety event is too slow. Real-time monitoring with automatic alerts is worth it anywhere temperature problems carry food safety risk.

## Scenario: Master Data Error Causes a Shipment and Billing Discrepancy

**Situation.** A new case-pack setup goes into the ERP for a reformulated condiment packet — the case count per pallet changed from 150 to 120 due to a packaging redesign. But the update only changed the warehouse system's pick setup, not the ERP's billing conversion.

**Business Impact.** For three weeks, invoices to restaurants are calculated using the old 150-count number, while the DC is actually shipping 120-count cases. Some restaurants are overbilled, others underbilled. Finance sees a spike in billing complaints from franchisees.

**Root Cause / Analysis.** The change request came from the packaging/procurement team and was carried out by the warehouse master data team — but the matching ERP/billing field wasn't part of that request. Nobody owned a full checklist of every system that needed updating for a case-pack change. It's a classic case of "the system someone remembered to update got updated correctly."

**Solution Analyst's Role.** Traced the billing mismatch back to the unit conversion error by comparing warehouse pick data against ERP invoice numbers, line by line, for a sample of affected orders — this is where SQL mattered, joining both data sets to spot exactly where the numbers diverged. Fixed the ERP conversion and worked with finance to calculate and send billing corrections to affected restaurants. Proposed and built a standard checklist for any case-pack/unit change, listing every system that must be updated together (ERP billing, WMS, transport load planning, demand planning), with sign-off required from each system's owner before the change counts as done.

**Systems Involved.** ERP (billing setup), WMS (pick and case-pack master data), master data change tracking, finance billing tools.

**Outcome/Resolution.** Billing corrections went out to about 40 affected restaurants over two weeks, along with a direct explanation — a needed trust-repair step with franchisees. The new master data checklist became a required step in the change process going forward.

**Lessons Learned.** Master data changes need one owner responsible for the entire scope of the change, not just the system that asked for it — a change is only "done" once every dependent system is checked, not just the one directly touched. Comparing data across systems directly is often the fastest way to catch and prove this kind of error.

## Scenario: M&A Integration Requires System Consolidation

**Situation.** The parent distribution company buys a smaller regional distributor to grow in a nearby market. The acquired company runs an older, different warehouse system and its own separate ERP with its own item and location codes.

**Business Impact.** Until the systems are merged, the two networks run as separate businesses — no shared view of combined stock, no way to move stock between them during a shortage, duplicate supplier contracts that could otherwise be combined for better pricing, and two sets of reports that don't add up cleanly for leadership.

**Root Cause / Analysis.** This isn't a failure — it's a planned integration challenge. The hard part is that "the same item" (say, a beef patty) may have completely different codes, units, and even specs (different supplier or recipe) between the two companies' master data. Fixing that isn't just a technical mapping job — it needs business decisions about which spec becomes the standard.

**Solution Analyst's Role.** Worked on the master data matching project: building a map between the acquired company's item/location codes and the parent's structure, and flagging cases where "the same" item actually had real spec differences needing a business call (which supplier/spec wins, or do both stay as separate items). Supported a phased cutover — first giving basic combined reporting across both systems, then moving the acquired company's data onto the parent ERP/WMS on a scheduled date, testing everything first in a sandbox using real historical data to catch mapping errors before they hit production.

**Systems Involved.** Both companies' ERP and WMS, master data matching tools, data migration tools, BI/reporting layer for interim combined visibility.

**Outcome/Resolution.** Combined reporting was live within two months (a lower-risk, faster win), while full system and master data consolidation took ten months, done region by region to limit risk. Several duplicate supplier deals were found and combined during the matching work, saving money as a bonus.

**Lessons Learned.** M&A system integration is as much a business-decision job (whose spec wins) as a technical mapping job — don't understaff it assuming it's "just" a data migration. An early, lower-risk win (combined reporting before full consolidation) builds confidence for the harder phases still to come.

## Scenario: Holiday Seasonal Surge Strains DC Labor and Transportation Capacity

**Situation.** A major holiday promotional period (a predictable yearly surge across the whole network, not a one-off item launch) is coming up. Forecast volume for the surge week is 45% above a normal week across almost every item at once — unlike a single-item promotion, this is a network-wide capacity problem.

**Business Impact.** DC labor, dock doors, and outbound transport are all fixed resources that don't scale up just because the forecast says to — you can't simply "order more" labor or trailers on short notice during peak season, since every other retailer is scaling up for the same holiday and competing for the same temp workers and carriers.

**Root Cause / Analysis.** This is a capacity planning problem, not a data error. The real question: can current DC throughput (dock doors, pick labor hours, staging space) and transport capacity (trailers, driver hours) actually handle the forecasted volume, and where will the tightest bottleneck hit first?

**Solution Analyst's Role.** Built a capacity-vs-demand model comparing forecasted volume by DC and day against each DC's past maximum throughput, to find which DCs would be over capacity on which days. Worked with transport planning to check trailer needs against contracted carrier capacity, flagging routes where costly spot-market capacity would likely be needed to cover the gap. Supported the response plan: temporary labor requests, extended shifts at tight DCs, and pre-building stock in the two weeks before the surge to spread out the peak instead of trying to move it all in one week.

**Systems Involved.** Demand/supply planning platform (surge forecast), WMS (DC throughput/labor data), TMS (trailer capacity and carrier contracts), labor management system (staff scheduling).

**Outcome/Resolution.** Pre-building about 30% of the forecasted surge volume in the two weeks before smoothed out peak-week DC workload, and booking carrier capacity early locked in most trailers at contract rather than spot rates. Two DCs still needed temporary extra labor and one weekend of extended hours, but the network avoided the service failures from a prior year's holiday surge that hadn't been planned this way.

**Lessons Learned.** Network-wide demand surges need capacity planning, not just an accurate forecast — even a perfect forecast fails if nobody checks whether the network can physically handle it. Pre-building stock ahead of a known surge is often cheaper and safer than trying to stretch capacity during the surge itself.

## Scenario: Inventory Write-Off from an Expired Slow-Moving SKU

**Situation.** A quarterly inventory review flags a specialty sauce — used only for one regional menu item — sitting at 55 days of supply against a 60-day shelf life at one DC, with sales slowing for the past two months.

**Business Impact.** Without action, this item is on track to expire in the warehouse, meaning a full write-off of what's left — a direct hit to inventory cost and the DC's write-off numbers for the quarter, and a visible red flag at the next inventory review.

**Root Cause / Analysis.** The regional menu item's sales had been slowly fading for months (a slow decline, not a sudden drop, which is why no single alert caught it) while the safety stock/replenishment settings for the item hadn't been reviewed to reflect that — the system kept ordering based on an old average that no longer matched real demand.

**Solution Analyst's Role.** Pulled the item's sales trend over six months to confirm the decline wasn't a one-off blip. Checked whether any nearby DC had higher sales on the same item (a case for moving stock there) versus a network-wide decline (a demand problem, not a distribution one) — here, the decline was network-wide. Ran a cross-team review (planning, procurement, finance) to decide next steps: negotiate a partial return/credit with the supplier for unopened cases where possible, run a short local promotion to sell through what could still move before expiry, and write off what couldn't be saved. Proposed a system change: an automatic alert when an item's trailing 8-week sales trend drops past a set point, so replenishment settings get flagged for review before days-of-supply creeps toward the shelf-life limit, instead of being caught only at the quarterly review.

**Systems Involved.** WMS (lot/expiry and sales data), inventory management/planning platform (replenishment settings), finance (write-off value and supplier credit tracking).

**Outcome/Resolution.** About 60% of the at-risk stock sold through via a short promotion and moving stock between DCs; the supplier agreed to a partial credit on some unopened cases; the rest (about 15% of the original at-risk volume) was written off. The sales-decline alert was built and is now a standing report reviewed monthly by inventory planners.

**Lessons Learned.** A slow, gradual demand decline is one of the hardest patterns to catch without a trend-based alert — no single "normal-looking" week trips a threshold, but the slow drift adds up. Replenishment settings need a regular trigger to get reviewed (by sales trend or by calendar), not a "set it and forget it" assumption that they stay right forever.

## Related Topics

- [End-to-End Supply Chain](01-End-to-End-Supply-Chain.md)
- [Demand Planning](02-Demand-Planning.md)
- [Inventory Management](05-Inventory-Management.md)
- [Procurement](07-Procurement.md)
- [Distribution Network](11-Distribution-Network.md)
- [Cold Chain Logistics](12-Cold-Chain-Logistics.md)
- [Master Data](16-Master-Data.md)
- [Supply Chain KPIs](18-Supply-Chain-KPIs.md)
- [Solution Analyst Handbook](19-Solution-Analyst-Handbook.md)
- [Supply Chain Glossary](21-Supply-Chain-Glossary.md)
