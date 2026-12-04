---
name: homebuilder-land-intelligence
description: Comprehensive intelligence and underwriting skill for residential land development. Use when analyzing regional developer competition, predicting homebuilder land acquisitions, scoring off-market GIS land leads, or generating institutional-grade land feasibility screens.
---

## Location rule — read first

This skill is not limited to a fixed state, county, city, or market.

1. On first use, check the current project or deal record for its location: state or province, county or equivalent, municipality, parcel or project address, and jurisdiction.
2. If no location is recorded, ask the user for the location before doing location-specific work.
3. Use the location from the current project or deal for that work only. When the project or deal changes, confirm the new location instead of carrying the old one forward.
4. Verify current local law, ordinance, agency process, data source, fees, and benchmarks for that location from primary sources. Examples, directories, and prior-market notes in this skill are finding aids only, not limits and not proof for a new location.
5. Record the location, source, and date on every output. Mark anything that cannot be traced to a source as unverified.


# Homebuilder Land Intelligence

This skill provides a unified framework for identifying, scoring, and underwriting residential land development opportunities. It synthesizes spatial data, corporate accounting signals, and competitive developer intelligence to identify off-market leads and evaluate land feasibility.

## Core Capabilities

1.  **Competitive Developer Intelligence:** Analyze regional lot suppliers to identify their structural weaknesses, geographic concentration, and capital constraints. Use this to pinpoint underserved parcel sizes and uncontested townships.
2.  **Predictive Sale Recognition:** Apply a 10-indicator framework (including STARM, ASC 810/470-40 disclosures, and MUD/CCN filings) to crack the "land-light" sourcing paradigm and predict future homebuilder projects, scale, and land pricing.
3.  **GIS Land Lead Pipeline:** Execute a 7-signal scoring model against county tax assessor and GIS data to identify highly motivated, individual-owned off-market land leads (e.g., long-tenure, absentee, estate/trust).
4.  **Land Acquisition Feasibility:** Generate rapid, structured "go/no-go" screens for land deals using a standardized 20-point checklist covering fatal flaws, market support, site entitlements, and financials.

## Workflow Instructions

### 1. Competitive Analysis & Opportunity Mapping
When asked to evaluate a specific regional market or analyze competitors:
- Read `references/competitive-analysis.md` for the profiling methodology.
- Identify the dominant regional lot developers and their builder relationships (e.g., asset-light builder, national builder).
- Map their "blind spots" (e.g., parcels too small for large operators, or rezoning risks they avoid).
- Recommend specific acquisition targets based on the Gap Analysis framework (e.g., 15-40 acre mid-size parcels, infrastructure-ready adjacencies).

### 2. Predicting Homebuilder Activity
When asked to forecast national homebuilder expansion, pipeline scale, or land pricing:
- Read `references/predictive-framework.md` to understand the 10 core indicators.
- Analyze SEC filings (10-Q, 10-K) for changes in VIE consolidation thresholds (ASC 810) and product financing arrangements (ASC 470-40).
- Check municipal regulatory filings (MUD bond authorizations, CCN wastewater amendments) for spatial layouts and construction onset timelines.
- Calculate deterministic future land basis using contract price escalation indexing and LTV financing constraints.

### 3. Sourcing Off-Market GIS Leads
When tasked with building a pipeline of off-market land leads in a specific county:
- Read `references/gis-lead-pipeline.md` for the 7-signal scoring model.
- Utilize county GIS FeatureServers or tax assessor data to extract parcel geometries and ownership records.
- **CRITICAL:** Apply the Individual Owner Filter to aggressively remove all LLCs, corporations, banks, and government entities. Only retain human individuals, estates, and trusts.
- Score the remaining parcels based on absentee status, length of ownership, and low assessed value per acre.
- Tier the leads (Tier 1: Score 3+, Tier 2: Score 2) for immediate outreach or nurture campaigns.

### 4. Feasibility Underwriting
When presented with a specific land parcel or deal:
- Use `templates/feasibility-sheet.md` to generate a structured evaluation.
- Methodically assess the four quadrants: Fatal-Flaw Screen, Market & Competition, Site & Entitlements, and Financial & Exit.
- Assign a Quick Score (/20) and provide a definitive verdict (GO, GO WITH CONDITIONS, RENEGOTIATE, or PASS).

## Bundled Resources

- `references/predictive-framework.md`: The 10-indicator model for decoding homebuilder land-light operations.
- `references/competitive-analysis.md`: Methodology for profiling regional developers and mapping acquisition gaps.
- `references/gis-lead-pipeline.md`: The 7-signal scoring model and strict legal entity filters for off-market lead generation.
- `templates/feasibility-sheet.md`: A 20-point rapid underwriting checklist and scoring template for land deals.
