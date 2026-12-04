---
name: land-development-master
description: End-to-end master skill for land acquisition, feasibility analysis, subdivision planning, and builder handoff. Orchestrates GIS data schemas, federal/county open data integration, predictive seller-intent modeling, due diligence protocols, and master engineering cost analysis. Use when analyzing raw land, underwriting subdivision plays, identifying off-market leads, or structuring the land development lifecycle from raw dirt to finished lot.
---

## Location rule — read first

This skill is not limited to a fixed state, county, city, or market.

1. On first use, check the current project or deal record for its location: state or province, county or equivalent, municipality, parcel or project address, and jurisdiction.
2. If no location is recorded, ask the user for the location before doing location-specific work.
3. Use the location from the current project or deal for that work only. When the project or deal changes, confirm the new location instead of carrying the old one forward.
4. Verify current local law, ordinance, agency process, data source, fees, and benchmarks for that location from primary sources. Examples, directories, and prior-market notes in this skill are finding aids only, not limits and not proof for a new location.
5. Record the location, source, and date on every output. Mark anything that cannot be traced to a source as unverified.


# Land Development Master Skill

This skill provides a comprehensive framework for the entire land development lifecycle, from identifying off-market leads using GIS data to final builder handoff. It synthesizes master engineering, environmental policy, financial feasibility, and strategic acquisition into a unified ecosystem. This skill orchestrates several specialized sub-skills to provide an integrated workflow.

## Core Workflows

The land development process is divided into four sequential modules. Follow the relevant module based on the user's current stage in the lifecycle.

### Module A: Off-Market Lead Generation (The Land Acquisition Engine)
Use this module when the goal is to find, score, and target motivated land sellers before properties hit the market.

1.  **GIS Data Fusion**: Combine county tax assessor parcel data with federal open data (DOT NAD, FEMA FIRMs, USGS DEM, Census TIGER, EPA EJScreen, HUD FMR, BLM PLSS).
2.  **Signal Scoring**: Apply the 7-signal distress model to identify motivated sellers.
3.  **Tiering & Outreach**: Rank leads into Tiers 1-4 based on the number of overlapping signals. Design outreach around situation-based messaging (e.g., legacy preservation, tax relief) rather than transactional pressure.

*Reference: `references/acquisition-signals.md` for detailed distress signals and outreach strategies.*

### Module B: Due Diligence & Feasibility (The Strategic Framework)
Use this module when evaluating a specific parcel for acquisition and development potential. This module integrates with the `land-surveying-and-mapping` skill for preliminary site assessment.

1.  **Preliminary Desktop Survey**: Utilize the `land-surveying-and-mapping` skill to generate a preliminary survey exhibit based on APN, including coordinate transformation, boundary plotting, and closure checks.
2.  **The "5-10 Minute Vet"**: Immediately verify legal road frontage (75-400 ft required depending on county) and basic utility access. Lack of legal access is a fatal flaw.
3.  **Physical Site Analysis**: Assess topography (steep slopes, rock outcroppings), soil quality (septic suitability), and environmental constraints (wetlands, floodways).
4.  **Regulatory Audit**: Review zoning, comprehensive plans, and Subdivision and Land Development Ordinances (SALDO). Identify required impact fees, land dedications, and permit pathways.
5.  **Highest and Best Use**: Calculate the net buildable area versus gross acreage to determine if the desired density is achievable.

*Reference: `references/regulatory-audit.md` for detailed zoning, SALDO, and permitting guidance.*

### Module C: Master Engineering & Subdivision Design (The Engineer's Blueprint)
Use this module when planning the layout, infrastructure, and yield of a subdivision.

1.  **Outside-In Design Sequence**: Design homes and lots first, backyards second, front yards third, and save the street layout for last. This aligns the development with natural topography and reduces earthwork by up to 20%.
2.  **Intersection Reduction**: Treat intersections as "the enemy." They consume valuable land, increase paving costs, and complicate drainage. Minimizing intersections directly increases premium lot yield.
3.  **Water Sensitive Design (WSD)**: Treat stormwater as an amenity. Use bioretention basins, rain gardens, and vegetated swales instead of expensive underground piping systems.
4.  **Subdivision Categorization**: Understand the differences between Exempt Plats, Minor Plats, and Major Plats for regulatory compliance.
5.  **Lot Yield Estimation**: Apply slide line logic and constraints (minimum area, frontage, setbacks) to estimate potential lot yield.

*Reference: `references/engineering-manual.md` for design principles and `references/subdivision-yield.md` for yield analysis guidance.*
*Script: `scripts/yield_calculator.py` for estimating lot yield.*

### Module D: Construction Sequencing & Financial Modeling (The Lifecycle)
Use this module when moving from approved plans to physical construction and final exit.

1.  **10-Step Construction Narrative**: Follow strict sequencing to avoid rework: Cost Review → Rough Grading → Wet Utilities → Dry Utilities → Road Improvements → Barriers/Walls → Fencing → Finish Grading → Flatwork → Landscaping/Amenities.
2.  **Financial Pro Forma**: Account for all hard costs (earthwork, paving, utilities), soft costs (engineering, testing), and heavy regulatory burdens (which average 24.3% of the final home price).
3.  **Builder Handoff**: Manage the orderly transfer of liability, including NPDES/SWPPP permits, performance bonds, and finished lot delivery.

*Template: `templates/investment-committee-memo.md` for generating institutional-grade investment memorandums.*

## Integration with Other Skills

This master skill orchestrates several specialized sub-skills. When executing specific tasks, invoke these skills as needed:

-   For preliminary site surveys and parcel reconstruction: Use `land-surveying-and-mapping`.
-   For lead generation execution: Read `gis-off-market-leads` and `gis-land-lead-pipeline`.
-   For detailed cost breakdowns: Read `land-development-cost-estimator`.
-   For builder viability scoring: Read `profitable-subdivision-play` and `builder-tract-feasibility`.
-   For comprehensive property reports: Read `landforge-feasibility` and `property-lookup`.
