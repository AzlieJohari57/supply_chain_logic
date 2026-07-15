# Solution Analyst Handbook

## Overview

Every other topic in this knowledge base is about the supply chain itself — demand, supply, inventory, warehouses, transport, and the systems that run them. This one is about *you*: the Solution Analyst who works across all of it.

If you're new to a HAVI-style distribution company, the title "Solution Analyst" can feel unclear. You're not a planner (you don't own a forecast). You're not a developer (you don't usually write production code). You're not a classic project manager (though you do a lot of the same work). What you actually do is take a business problem — "restaurants keep running out of a new sauce," "the customer wants new rules for limited-time items," "finance needs a report that matches up three systems" — and turn it into a real system change: requirements, setup, testing, training, and a result you can measure.

Think of a Solution Analyst as a translator between two languages that rarely understand each other: the language of supply chain work (service levels, lead times, safety stock, warehouse space) and the language of systems (tables, fields, screens, rules). The best Solution Analysts aren't the best at either language alone — they're the best at translating between them without losing meaning.

## Why this matters

Supply chain companies like HAVI run on big systems — SAP, Blue Yonder, o9, Manhattan, EDI networks — that are powerful but complex. Business people (category managers, DC operations directors, transport teams) know their problem well but usually can't explain it in terms a system can act on. IT teams know what the system can do, but usually don't know enough about daily operations to know what *should* be built.

Without someone in the middle, two things go wrong all the time:

- **Business-driven failure**: a stakeholder describes a symptom ("we keep running out of buns"), IT builds a fix for the symptom, and it misses the real cause (a safety stock formula that ignores extra demand from a promotion). The problem comes back a few weeks later.
- **IT-driven failure**: a system gets built exactly to spec, but nobody checked it against how people actually work. It goes live, warehouse staff can't use it, or the numbers don't match what planners expect, and people stop using it.

The Solution Analyst exists to stop both problems. You ask the right questions early, write down a shared understanding, and stay involved through build, test, and rollout so nothing gets lost along the way.

## Business problem being solved

At the highest level, a Solution Analyst turns an unclear business need into a clear, testable system change — fast and cheap enough that the business doesn't just go build a workaround spreadsheet instead.

More specifically:

- Business people often don't know what's possible in the system, so they ask for the wrong thing, ask too narrowly, or ask for something that's already partly solved elsewhere.
- Systems are set up by many people over many years. Nobody sees every rule, so a "simple" change can cause surprise problems.
- Requirements that aren't written down clearly cause rework, missed deadlines, and blame between business and IT.
- Testing that isn't based on real business situations lets bugs reach production, where they cost more and are more visible.
- Systems that launch without training get bypassed — people quietly go back to the "shadow spreadsheet" instead of using the real system.

## Business objectives

- Fix the real problem, not just the symptom in the original request.
- Cut rework by getting requirements right before development starts.
- Protect data and process quality — a "quick fix" that breaks master data or another report is a net loss.
- Write things down (specs, process maps, decisions) so knowledge doesn't live in just one person's head.
- Drive adoption — a system change only creates value once people actually use it correctly.
- Balance speed and care — the business can't wait six months for a perfect fix to this week's stockout, but moving too fast without any discipline just creates new problems.

## Where this fits in the end-to-end supply chain

The Solution Analyst doesn't sit in one part of Plan/Source/Make/Deliver/Return — you work across all of them, wherever a business process touches a system. Most Solution Analysts do specialize (say, "the replenishment systems analyst" or "the transport/TMS analyst"), but the core skills stay the same wherever you land.

```mermaid
flowchart TB
    subgraph BIZ["Business Stakeholders"]
        CAT["Category / Menu Teams"]
        OPS["DC & Transportation Ops"]
        PLAN["Demand / Supply Planners"]
        FIN["Finance"]
    end

    subgraph SA["Solution Analyst"]
        REQ["Requirements Gathering"]
        SPEC["Functional Specs"]
        CFG["System Configuration"]
        TEST["Testing / UAT"]
        TRAIN["Training / Change Mgmt"]
    end

    subgraph IT["IT / Engineering"]
        DEV["Developers"]
        ARCH["Architects / DBAs"]
        SUP["L2/L3 Support"]
    end

    subgraph SYS["Enterprise Systems"]
        ERP["ERP (SAP)"]
        PLAN_SYS["Planning (o9/Blue Yonder/Kinaxis)"]
        WMS["WMS (Manhattan)"]
        TMS["TMS"]
        BI["BI / Reporting"]
    end

    CAT --> REQ
    OPS --> REQ
    PLAN --> REQ
    FIN --> REQ
    REQ --> SPEC --> DEV
    DEV --> CFG
    ARCH -.-> CFG
    CFG --> TEST
    TEST --> TRAIN
    TRAIN --> BIZ
    SUP -.supports.-> SYS
    CFG --> ERP
    CFG --> PLAN_SYS
    CFG --> WMS
    CFG --> TMS
    ERP --> BI
    PLAN_SYS --> BI
```

## Stakeholders involved

- **Business stakeholders** — category/menu teams, DC operations directors, transport managers, finance, quality/food safety. They feel the pain and define what "better" looks like.
- **Planners and analysts** (demand, supply, inventory, transport) — your most frequent day-to-day partners, who run the processes you're improving.
- **IT/Engineering** — developers, architects, and DBAs who build and maintain the systems. You write the spec they build from.
- **Product/Program Managers** — own the roadmap and priorities. You give them clear, sized requirements.
- **QA/Test teams** — in bigger companies, they help with testing, though often the Solution Analyst is the main tester.
- **Solution Architects** — design how the system landscape should look. You go to them when a requirement doesn't fit existing setup.
- **End users** — DC clerks, planners, replenishment analysts, customer service reps. They'll click the actual buttons, so their adoption is your real measure of success.
- **Executive sponsors** — fund the project and need plain-language updates that connect technical progress to business impact.

## Inputs

- Business requests, incident tickets, and "we need X" conversations (often unclear at first).
- Existing process notes, system setup, and master data.
- Historical data (transactions, exception reports, KPI trends) to check the size of the problem.
- Old specs, decision logs, and system notes you have to dig up.
- Stakeholder availability and company priorities.
- Vendor documentation for the platforms in use (SAP, Blue Yonder, o9, Manhattan, etc.).

## Outputs

- Business requirements documents (BRDs) and functional specs (FSDs).
- Process flow diagrams and current-state/future-state maps.
- System configuration changes, or specs handed to developers.
- Test plans, test scripts, and sign-off from user testing (UAT).
- Training material and quick guides for end users.
- Support right after go-live, and fixing early defects.
- Updated data dictionaries and system notes for the next analyst.

## Common terminology

- **BRD (Business Requirements Document)** — captures the business need, in plain business language, before any solution is designed.
- **FSD (Functional Specification Document)** — turns the BRD into system-specific, testable detail (fields, rules, screens).
- **User story** — a requirement written from the user's view ("As a DC planner, I need days-of-supply flagged in red when it passes shelf life, so I can act before it expires").
- **UAT (User Acceptance Testing)** — real end users check that a built solution works, before it goes live.
- **Hypercare** — the period of extra-close support right after go-live, when problems are most likely to show up.
- **Gap analysis** — comparing what the system does today against what it needs to do, to find what must change.
- **RTM (Requirements Traceability Matrix)** — a table linking every requirement to its spec, test case, and sign-off, so nothing gets missed.
- **Configuration vs. customization** — configuring uses the system's built-in settings; customization means writing new code, which costs and risks more.
- **Change request (CR)** — a formal ask to change scope, behavior, or timeline after a project has already started.
- **Sprint / backlog** — in agile teams, work is organized into ranked to-do lists (backlogs) and short time blocks (sprints), not one big plan.
- **Cutover** — the planned switch from the old system/process to the new one, including moving data and going live.
- **RACI** — Responsible/Accountable/Consulted/Informed — a simple way to show who does what on a project.

## Important KPIs

Solution Analysts are measured less on supply chain KPIs directly and more on delivery and adoption — but your work should still move the underlying supply chain numbers.

| KPI | What it measures |
|---|---|
| Requirements defect rate | % of requirements that had to be reworked after development started (a sign of weak upfront analysis) |
| UAT defect count/severity | Number and seriousness of issues found during testing — many late in UAT is a red flag |
| On-time delivery | Whether the change went live on the promised date |
| Adoption rate | % of target users actually using the new system, instead of going back to old workarounds |
| Post-go-live incident volume | Number of issues in the 30-60 days after go-live (hypercare) |
| Business KPI movement | The actual supply chain metric the project aimed at (like OTIF or forecast accuracy), before vs. after |
| Documentation completeness | Whether specs, test scripts, and training material exist and are current |

## Common business decisions

- Should this be solved with configuration (fast, low-risk) or custom development (slower, riskier, but more lasting)?
- Build a permanent fix now, or a manual workaround to stop the bleeding while a proper fix gets scoped?
- How do you rank a backlog of requests from different stakeholders with different urgency?
- Is this a real business need, or a one-off preference that adds long-term maintenance cost for little benefit?
- When should you escalate to a Solution Architect because it touches core system design, not just configuration?
- How much testing is "enough" for the risk level of the change (a safety stock formula change needs more care than a cosmetic report change)?
- Should you roll out in phases (one DC, one region) or all at once across the network?

## Real-world examples

**New replenishment rule for a promotional item.** A customer's marketing team announces a six-week national promotion three months out. The current replenishment logic can't tell "promo lift" apart from normal demand, so DC planners manually override orders every promotion — a repeated, error-prone workaround. A Solution Analyst is asked to build a permanent way to handle promo lift inside the replenishment engine. This becomes the running example later in this document.

**Reporting reconciliation project.** Finance notices the inventory value report in Power BI doesn't match the warehouse system's on-hand report — about 2% off most weeks. Small enough to ignore for a year, big enough to matter at scale. A Solution Analyst traces it and finds a timing mismatch (the warehouse system snapshots at midnight, the ERP at 6 AM), not a data error — a fix that needed a lot of digging but no code change.

**System consolidation after acquisition.** The company buys a regional distributor that runs a different warehouse system. A Solution Analyst works on matching the acquired company's item and location codes to the parent company's structure, so the two networks can eventually run on one system.

## Enterprise systems involved

A Solution Analyst should build working comfort (not deep expert-level setup skill on day one) with the systems in their area:

- **SAP ECC/S4HANA** — master data, transactions, orders, finance.
- **SAP IBP, o9, Blue Yonder Luminate, Kinaxis RapidResponse** — planning tools (demand, supply, inventory).
- **Manhattan Associates WMS** — running the warehouse.
- **TMS platforms (Oracle TMS, SAP TM, or carrier portals)** — planning and running transport.
- **EDI/B2B integration layers** — exchanging data with suppliers, carriers, and customers.
- **Power BI / Tableau** — reports and KPI dashboards.
- **SQL** — for checking the underlying tables directly when the front-end screens don't answer your question fast enough.
- **JIRA/Azure DevOps/ServiceNow** — tracking requirements, backlog, and defects.
- **Confluence/SharePoint** — where documentation lives.

## Data flow

This isn't system-to-system data flow — it's how a requirement moves through your own process, from an unclear ask to a tested system change.

```mermaid
sequenceDiagram
    participant Biz as Business Stakeholder
    participant SA as Solution Analyst
    participant Arch as Solution Architect
    participant Dev as Developer/Configurator
    participant User as End User

    Biz->>SA: Describes problem/need
    SA->>Biz: Discovery questions, current-state mapping
    SA->>SA: Draft BRD/FSD
    SA->>Arch: Review for architectural fit (if complex)
    Arch-->>SA: Design guidance / constraints
    SA->>Dev: Handoff spec, acceptance criteria
    Dev-->>SA: Built solution in test environment
    SA->>SA: Execute test plan
    SA->>User: UAT session, walkthrough
    User-->>SA: Feedback, sign-off or defects
    SA->>Dev: Defect list (if any)
    Dev-->>SA: Fixes
    SA->>Biz: Go-live readiness confirmation
    SA->>User: Training / job aids
    SA->>SA: Hypercare monitoring
```

## Common challenges

- **Unclear or shifting requirements** — stakeholders often don't fully know what they want until they see something built, so scope can drift if you don't manage it.
- **Stakeholders wanting different things** — DC ops wants one thing, finance wants another. You have to sort it out or escalate.
- **Legacy system complexity** — years of built-up setup and workarounds mean a "simple" change can have effects nobody remembers documenting.
- **Data quality problems that look like bugs** — half of "the system is wrong" tickets are actually bad master data.
- **Testing time cut by schedule pressure** — UAT is often the first thing cut when a project runs late, which is exactly backwards.
- **Resistance to change** — users burned by past changes are skeptical and won't adopt something new just because it launched.
- **Knowledge silos** — the one person who understood an old setup leaves the company, and nobody wrote it down.
- **Balancing speed and depth** — a stockout or compliance gap often needs a fast interim fix even while the "right" long-term fix is still being built.

## Best practices

- Always ask "what problem are you really trying to solve" before "what do you want built" — stakeholders often propose a solution when what you need is the actual problem.
- Map the current process before designing the new one — you can't fix what you haven't fully mapped out.
- Write requirements you can test — if you can't write a test case from a requirement line, it's not clear enough yet.
- Keep a running decision log for every project — who decided what, when, and why.
- Include real end users in UAT, not just their managers — the people who use the system daily catch different problems.
- Sketch or mock up complex changes before full build — a wireframe or sample report saves a lot of rework.
- Don't skip documentation just because "the project is done" — the system will outlive your involvement.
- Build trust across both business and IT — your effectiveness depends heavily on relationships, not just technical correctness.
- Learn to query the database directly (SQL) instead of only relying on front-end screens — it's often the fastest way to check what's really happening.

## How a Solution Analyst interacts with this topic

Since this whole document is about the Solution Analyst role, this section walks through a full, realistic project from start to finish — the promotional replenishment example from above.

**1. Intake.** A DC operations director emails: "Every time we run a national promotion, planners manually override replenishment orders for two weeks, and it's error-prone — we had a stockout last quarter because someone forgot to override at three DCs." You're assigned the request.

**2. Discovery.** You meet with DC planners (who do the manual overrides today), demand planning (who owns the promo forecast), and the customer's marketing team (who own the promo calendar and know how far ahead uplift numbers are known). You ask: How is the override calculated today? Is it done the same way at every DC? What data could feed an automatic rule? You map the current process as a flowchart and confirm it with the group — this step alone often reveals disagreement ("wait, that's not how I do it"), which is good to catch early.

**3. Requirements documentation.** You write a BRD: the business need (stop manual promo overrides, cut stockout risk, use the same method at every DC), the business rules (how uplift % should apply, which items are in scope, how far ahead the promo calendar must be loaded), and a testable target ("when a promo flag and uplift % are set on an item/location for a date range, the order quantity equals baseline forecast times 1 plus uplift%, rounded to case-pack, for that date range").

**4. Functional spec.** With a solution architect and developer, you turn the BRD into an FSD: which table holds the promo flag, what new fields are needed, the exact calculation logic, what happens at the promo's start/end dates, and how existing manual overrides get handled during the switch (turned off, or allowed alongside the new rule?).

**5. Build.** The development team builds it in a test environment. You stay involved — answering questions and checking early versions against the spec, instead of waiting until it's called "done."

**6. Testing.** You write test cases for the target behavior and edge cases: a promo starting mid-week, a promo overlapping two others, an item with no sales history, a case-pack rounding case, a cancelled promo. You test these yourself first, then run a UAT session with real DC planners, walking through real scenarios and capturing feedback and sign-off.

**7. Defect resolution.** UAT finds a problem: the uplift is applying to a sub-item (a component ingredient) that shouldn't get the promo flag. You log it, work with the developer on a fix, and retest.

**8. Deployment/cutover.** You plan the go-live: which DCs go first (often a pilot region), the rollback plan if something breaks, and how the switch from manual to automatic logic is timed so nobody double-counts uplift during the changeover week.

**9. Training.** You build a short guide and run a walkthrough for DC planners on how promo flags now get set and watched, and what to do if the order quantity looks wrong (a manual override is still available, just not the default anymore).

**10. Hypercare.** During the first live promotion under the new logic, you watch closely — checking order quantities look right, that planners aren't quietly reverting to manual overrides out of habit, and that no other system (inventory, transport capacity) is caught off guard by the new order pattern.

**11. Close-out.** You update the system documentation, note the final logic and any known gaps (like "doesn't yet support region-specific uplift %, flagged for later"), and hand off notes to whoever supports this area going forward.

```mermaid
flowchart LR
    A[Intake / Business Request] --> B[Discovery & Current-State Mapping]
    B --> C[BRD: Business Requirements]
    C --> D[FSD: Functional Spec]
    D --> E[Build / Configuration]
    E --> F[Test Plan & Execution]
    F --> G[UAT with End Users]
    G --> H{Defects?}
    H -- Yes --> E
    H -- No --> I[Deployment / Cutover]
    I --> J[Training / Change Management]
    J --> K[Hypercare Support]
    K --> L[Documentation & Close-Out]
```

## Common interview/workplace questions

1. **"Tell me about a time you had to turn a vague business request into a clear requirement."** — Describe a real discovery process (who you talked to, what questions found the real need). Show the before (vague ask) and after (clear, testable requirement).
2. **"Walk me through how you'd gather requirements for a new feature."** — Talk about mapping the current process first, asking "why" a few times to get past the proposed solution to the real problem, and including actual end users, not just their managers.
3. **"How do you handle two stakeholders who want different things?"** — Explain the tradeoffs clearly (cost, time, risk of each choice) and escalate the decision to whoever owns that call, instead of trying to please everyone or deciding it alone.
4. **"Describe a project that didn't go as planned. What happened and what did you learn?"** — Show ownership and a specific lesson (for example: "I learned to get sign-off from actual end users, not just their manager, because UAT caught things a manager-only review missed"), not blame-shifting.
5. **"How comfortable are you with SQL? Give an example of using data to find a problem."** — Have a real example ready: a query you wrote to trace a mismatch, and what you found. Basic SQL skills (joins, grouping, filtering) are usually enough if you can show real use.
6. **"How would you test a change to a safety stock calculation before go-live?"** — Mention recalculating a sample of items by hand to check the system's output, testing edge cases (no demand history, extreme lead time swings), and having planners in UAT who'll notice if numbers "look wrong" even if they pass a test case.
7. **Case study: "A DC says a customer's order didn't ship on time. How do you investigate?"** — Walk through it step by step: check the order status, trace backward (was inventory available? a labor issue? a transport capacity issue? a late supplier delivery?), and figure out if it's a one-off or a pattern needing a real fix.
8. **"What's the difference between a BRD and an FSD, and why do you need both?"** — BRD captures the business need in plain language for agreement; FSD turns it into system-specific, testable detail for developers. Skip the BRD and you risk building the wrong thing; skip the FSD and requirements stay too vague to test.
9. **"How do you prioritize a backlog when everything feels urgent?"** — Mention frameworks like impact vs. effort, and partnering with a product owner or sponsor so prioritizing is a shared, open decision, not one you make alone.
10. **"Where do you see yourself in three years?"** — Show you understand the normal career paths (see below) and have a sense of which direction appeals more — deeper technical work, or broader stakeholder ownership.

## Skills required

- **Supply chain knowledge** — you don't need to be an expert, but you need to understand the process you support (forecasting, replenishment triggers, warehouse flow) well enough to spot a requirement that doesn't make sense operationally.
- **SQL and data analysis** — the most useful technical skill; being able to check data yourself, instead of trusting a screen or a colleague's claim, speeds up root-cause work a lot.
- **Requirements gathering and writing** — structured interviewing, active listening, and writing things down precisely.
- **Stakeholder management** — building trust with people who don't report to you, managing expectations, and speaking your audience's language (executives want business impact; developers want exact logic).
- **Systems/configuration literacy** — comfort in ERP/planning/WMS/TMS platforms, understanding master data, and knowing enough about configuration to scope realistic solutions.
- **Testing/UAT discipline** — writing real test cases and actually running them, instead of assuming a build "looks right."
- **Written communication** — specs, training material, and status updates make up a big share of the actual work.
- **Basic project management** — sequencing work, tracking dependencies, and managing a timeline, even without the formal PM title.

## A typical week in the life

A normal week for a mid-level Solution Analyst supporting a QSR distribution client includes:

- Two or three stakeholder meetings (a requirements session, a status update, a working session with IT on a defect).
- Several hours of hands-on system/data work — querying tables, checking configuration, validating a report.
- Writing or updating a spec, test script, or training document.
- Handling a production issue that lands on your desk because it touches your area.
- Reviewing a colleague's spec or test plan, or having your own reviewed.
- Some "unglamorous" admin work — updating a ticket, chasing a sign-off, writing down a decision from a meeting so it doesn't get re-argued later.

The mix shifts with the project phase — discovery weeks are meeting-heavy, testing weeks are detail-heavy, go-live weeks are stressful and reactive.

## Career progression

- **Solution Analyst** — learning the craft: functional knowledge, tool skills, requirements and testing discipline, usually in one area (like replenishment or transport systems).
- **Senior Solution Analyst** — owns bigger or less-defined projects on their own, mentors junior analysts, and often builds deeper expertise across areas or a specific platform (like "the o9 person" or "the Manhattan WMS person").
- **Lead Analyst / Solution Architect** — moves from "how do we configure this" to "how should this system landscape be designed," making cross-project decisions and setting standards.
- **Product Manager (Supply Chain Systems)** — shifts from doing requirements to owning the roadmap — deciding what gets built and why.
- **Program/Delivery Manager** — for those drawn more to coordination and stakeholder management than technical design.

Most people find their preference between the architecture track (deeper technical/systems design) and the product/program track (broader stakeholder ownership) within their first few years. Both are valid paths — the Solution Analyst role is built to expose you to both so you can find your fit.

## Summary

A Solution Analyst is the translator between business need and system reality. You're the person who can sit in a room with a DC operations director and a developer and make sure they're solving the same problem. The job blends supply chain knowledge, data/systems skill, and disciplined work from requirements to testing, all wrapped in constant communication. It rewards curiosity (always asking "why" one more time), rigor (writing testable requirements and actually running test plans), and humility (writing down decisions so the next person doesn't have to relearn them the hard way). Master this and you become the person every team wants on their project, because you make hard problems solvable.

## Related Topics

- [End-to-End Supply Chain](01-End-to-End-Supply-Chain.md)
- [Enterprise Systems](17-Enterprise-Systems.md)
- [Enterprise Business Processes](15-Enterprise-Business-Processes.md)
- [Master Data](16-Master-Data.md)
- [Supply Chain KPIs](18-Supply-Chain-KPIs.md)
- [Business Scenarios](20-Business-Scenarios.md)
- [Supply Chain Glossary](21-Supply-Chain-Glossary.md)
- [Resources](Resources.md)
