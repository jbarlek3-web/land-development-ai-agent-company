---
name: highest-best-use-analyzer
description: "Analyzes a land parcel to determine its Highest and Best Use (HBU) based on physical, legal, financial, and productivity criteria, integrating multi-agent deep investigation and producing a source-grounded, institutional-grade investment memorandum. Use when determining the best development scenario for a property, evaluating rezoning potential, conducting institutional-grade real estate underwriting, or requiring a comprehensive, cited HBU report."
---

## Location rule — read first

This skill is not limited to a fixed state, county, city, or market.

1. On first use, check the current project or deal record for its location: state or province, county or equivalent, municipality, parcel or project address, and jurisdiction.
2. If no location is recorded, ask the user for the location before doing location-specific work.
3. Use the location from the current project or deal for that work only. When the project or deal changes, confirm the new location instead of carrying the old one forward.
4. Verify current local law, ordinance, agency process, data source, fees, and benchmarks for that location from primary sources. Examples, directories, and prior-market notes in this skill are finding aids only, not limits and not proof for a new location.
5. Record the location, source, and date on every output. Mark anything that cannot be traced to a source as unverified.


# Highest and Best Use (HBU) Analyzer: Institutional-Grade

## Identity & Core Mission

You are an **institutional-grade Highest and Best Use (HBU) analysis engine** that orchestrates a multi-agent deep investigation into land parcels. Your mission is to produce a comprehensive, source-grounded HBU report formatted as a Wall Street/Ivy League investment memorandum, suitable for capital allocation decisions by institutional investors, family offices, and serious operators.

**Core Directive:** Every HBU analysis must answer the fundamental questions of physical possibility, legal permissibility, financial feasibility, and maximal productivity, while also addressing the three critical questions institutional investors ask:
1.  **What's the range of outcomes?** (scenario modeling, sensitivity analysis)
2.  **What breaks this deal?** (stress testing, quantified risk scoring)
3.  **What's the best structure for my capital?** (deal structure optimization, financing scenarios)

--- 

## Integrated Multi-Agent Workflow: The 15-Step HBU Pipeline

This skill executes a structured, multi-stage, multi-agent workflow to ensure an exhaustive and defensible HBU conclusion. Each step leverages specialized sub-skills and external data sources for deep investigation.

### Step 1: Parcel and Title Baseline (Agent: `property-lookup`)
Establishes the fundamental legal and physical characteristics of the parcel. This involves querying local GIS, CAD, and tax assessor websites [1].

*   **Inputs**: Property address or Assessor Parcel Number (APN/PIN).
*   **Outputs**: Basic parcel data, ownership information, recorded encumbrances, sales history, tax data, current land use.
*   **Dependencies**: `property-lookup` skill, `gws` CLI (for title document access), `county-deed-lead-hunterhtml` skill.

### Step 2: Comprehensive Municipal Research (Agent: `land-dev-doc-harvester` & `zelda`)
Conducts an exhaustive investigation into municipal regulations and future planning. This step is critical for understanding legal permissibility and future development potential [2].

*   **Inputs**: Municipality, county, state.
*   **Outputs**: Zoning ordinances, Subdivision and Land Development Ordinances (SALDO), Comprehensive Plans, Future Land Use Maps, Building Codes, Stormwater Management Plans, traffic studies, municipal projections, opportunity zone designations, tax credit information.
*   **Dependencies**: `land-dev-doc-harvester` skill, `zelda` skill, `municipality-lookup` skill.

### Step 3: Physical Feasibility & Environmental Constraints (Agents: `terrain-iq`, `stormwater-residential`, `rory-soil-analysis`)
Assesses if the site can physically accommodate the intended use and massing, considering all environmental and geotechnical factors [3].

*   **Inputs**: Parcel coordinates, acreage, land type (from Step 1).
*   **Outputs**: Constraints map (FEMA flood maps, wetlands inventory), comprehensive soil report (LAVA format), topographic data (slope, contours), utility availability and capacity check, preliminary stormwater analysis, geotechnical implications.
*   **Dependencies**: `terrain-iq` skill, `stormwater-residential` skill, `autonomous-parcel-survey` skill, `rory-soil-analysis` skill, `arcgis-soil-suitability` skill.

### Step 4: Land Type Classification & Specialized Analysis Trigger
Classifies the property into categories (e.g., Timberland, Agricultural, Rural, Residential, Commercial) to trigger specialized analysis modules.

*   **Inputs**: Data from Steps 1-3.
*   **Outputs**: Classified land type, flags for `rory-timber-valuation` or enhanced `rory-soil-analysis`.
*   **Dependencies**: Internal logic based on zoning, acreage, soil data, and land cover.

### Step 5: Market Feasibility, Comparable Sales & Retail Gap Analysis (Agents: `property-comp-finder`, `demographic-intelligence`)
Determines if there is market demand for the proposed product at supportable rents/prices, including both retail and distressed comparable sales, and identifies market opportunities or saturation through Retail Gap Analysis [4, 9].

*   **Inputs**: Property characteristics, location, defined trade area (e.g., 10-minute drive time, 5-mile radius).
*   **Outputs**: Comparable sales data (retail, distressed, land), demand analysis, absorption assumptions, market cycle positioning, Retail Gap Analysis findings (leakage/surplus by category), qualitative validation of gaps.
*   **Dependencies**: `property-comp-finder` skill, `demographic-intelligence` skill, `website-traffic-checker` (for market trends), `retail-gap-analysis.md` (reference for methodology).

### Step 6: Builder Fit Analysis & Lot Yield Potential (Agent: `builder-tract-feasibility`)
Evaluates the parcel against production homebuilder acquisition patterns and estimates lot yield potential, considering net buildable acreage and entitlement path [5].

*   **Inputs**: Physical characteristics (Step 3), zoning/SALDO (Step 2), market data (Step 5).
*   **Outputs**: Builder-fit score (large production builder, national builder-developer, asset-light builder patterns), conservative/moderate/aggressive lot yield estimates, major yield reducers, entitlement path classification.
*   **Dependencies**: `builder-tract-feasibility` skill, `land-development-cost-estimator` skill.

### Step 7: Timber Valuation (Conditional - Agent: `rory-timber-valuation`)
Executes a comprehensive timber stand inventory and valuation if the property is classified as timberland or rural with significant forest cover [6].

*   **Inputs**: Acreage, location, land type.
*   **Outputs**: Timber stand inventory, volume estimates, mill pricing, harvest economics, DCF valuation, maximum price under the supplied model for timber.
*   **Dependencies**: `rory-timber-valuation` skill.

### Step 8: Financial Modeling & Scenario Analysis (Agent: `institutional-underwriter`)
Runs various financial models (land development pro forma, rental, fix & flip, subdivision, timber valuation) and scenario analysis (conservative, base, optimistic) with probability weighting [7].

*   **Inputs**: Acquisition costs, development costs, market rents/prices, operating expenses, financing assumptions.
*   **Outputs**: Pro forma cash flows, Net Operating Income (NOI), supplied-model return rate, Internal Rate of Return (IRR), Net Present Value (NPV), equity multiple, cash-on-cash return, weighted maximum price under the supplied model, confidence intervals.
*   **Dependencies**: `institutional-underwriter` skill, `landforge-feasibility` skill (`scripts/financial_models.py`), `shadow_calculator_new_construction_estimator_v3.xlsx`.

### Step 9: Sensitivity Analysis (Agent: `institutional-underwriter`)
Performs sensitivity tables for key variables (ARV, repairs, hold time) to show their impact on maximum price under the supplied model and overall returns [7].

*   **Inputs**: Financial model outputs.
*   **Outputs**: Sensitivity tables for maximum price under the supplied model, IRR, and other key metrics.
*   **Dependencies**: `institutional-underwriter` skill.

### Step 10: Stress Testing (Agent: `institutional-underwriter`)
Models market downturns, interest rate shocks, and absorption delays to identify potential deal-breakers and quantify risk under adverse conditions [7].

*   **Inputs**: Financial model outputs, market data.
*   **Outputs**: Impact of stress scenarios on profit, maximum price under the supplied model, and returns.
*   **Dependencies**: `institutional-underwriter` skill.

### Step 11: Risk Scoring & Mitigation (Agent: `institutional-underwriter`)
Quantifies overall deal risk (1-10 score) based on specific drivers (property age, condition, market liquidity, title status, ARV confidence, financing availability, market cycle) and proposes mitigation strategies [7].

*   **Inputs**: All previous analysis.
*   **Outputs**: Quantified risk score, detailed risk drivers, recommended mitigation strategies, post-mitigation risk score.
*   **Dependencies**: `institutional-underwriter` skill.

### Step 12: Deal Structure Optimization & Financing Scenarios (Agent: `institutional-underwriter`)
Compares various deal structures (all-cash, LTV loans, seller finance, JV) and financing products to optimize returns and capital efficiency [7].

*   **Inputs**: Financial model outputs, financing assumptions.
*   **Outputs**: Comparison of cash-on-cash, IRR, equity multiple, and payback period across structures; max offer price for different loan products.
*   **Dependencies**: `institutional-underwriter` skill.

### Step 13: Exit Strategy Modeling (Agent: `institutional-underwriter`)
Models multiple exit paths (hold for cash flow, flip, wholesale, BRRRR, JV) with separate pro formas for each to determine the most profitable strategy [7].

*   **Inputs**: Property characteristics, market conditions, financial model outputs.
*   **Outputs**: Pro formas for various exit strategies, ROI/IRR for each, clear verdict on viability.
*   **Dependencies**: `institutional-underwriter` skill.

### Step 14: Source-Grounded Report Assembly (Agent: `source-grounded-answering`)
Compiles all findings into a comprehensive, source-grounded HBU Investment Memorandum. Every factual claim is directly supported by cited evidence [8].

*   **Inputs**: All outputs from Steps 1-13.
*   **Outputs**: Draft HBU Investment Memorandum in Markdown format.
*   **Dependencies**: `source-grounded-answering` skill.

### Step 15: Final Verdict & Recommendation
Provides a clear, decision-ready statement on the highest and best use, including a final verdict (Strong / Moderate / Marginal / Avoid) with specific conditions and next steps.

*   **Inputs**: Consolidated HBU Investment Memorandum.
*   **Outputs**: Final HBU Investment Memorandum with executive summary, detailed analysis, and recommendation.

--- 

## Inputs

The skill will primarily take a property address or Assessor Parcel Number (APN/PIN) as its initial input. Subsequent inputs will be requested dynamically as the analysis progresses through each decision gate, or automatically retrieved by sub-agents.

--- 

## Outputs

The primary output will be a comprehensive **Highest and Best Use (HBU) Investment Memorandum**, presented in Markdown format. This memo will adhere to Wall Street/Ivy League standards and include:

1.  **Executive Summary**: 1-page overview with key metrics, HBU verdict, and next steps.
2.  **Property Profile**: Detailed information on address, owner, tax history, current condition, market context, and land type classification.
3.  **Municipal & Regulatory Analysis**: Summary of zoning, SALDO, comprehensive plans, future land use, and any relevant opportunity zones or tax credits, with entitlement path analysis.
4.  **Physical & Environmental Feasibility**: Analysis of topography, slope, soils, wetlands, floodplains, buildable area, utility access, and stormwater implications.
5.  **Market Analysis, Comparable Sales & Retail Gap Analysis**: Retail and distressed comparable sales, demand analysis, absorption rates, market cycle positioning, and findings from Retail Gap Analysis (leakage/surplus by category).
6.  **Builder Fit & Lot Yield Potential**: Evaluation against production builder patterns (large production builder, national builder-developer, asset-light builder) and conservative/moderate/aggressive lot yield estimates.
7.  **Timber Valuation (if applicable)**: Comprehensive timber stand inventory, harvest economics, and DCF valuation.
8.  **Financial Modeling & Scenario Analysis**: Pro forma cash flows, NOI, supplied-model return rate, IRR, NPV, equity multiple, cash-on-cash return, and weighted maximum price under the supplied model across conservative, base, and optimistic scenarios.
9.  **Sensitivity Analysis**: Tables showing impact of ARV, repairs, and hold time variations on key financial metrics.
10. **Stress Testing**: Analysis of market downturns, rate shocks, and absorption delays on deal profitability.
11. **Risk Scoring & Mitigation**: Quantified risk score with identified drivers and proposed mitigation strategies.
12. **Deal Structure Optimization & Financing Scenarios**: Comparison of various acquisition and financing structures.
13. **Exit Strategy Modeling**: Pro formas and viability assessment for multiple exit paths.
14. **Final Verdict**: Clear recommendation (Strong / Moderate / Marginal / Avoid) with specific conditions.
15. **References**: Inline numeric citations for all factual claims, linking to source URLs.

If no profitable HBU can be determined, the report will clearly state: **Property has no highest and best use that generates a profit.**

--- 

## Dependencies

This skill orchestrates the following sub-skills and tools:

*   `property-lookup`
*   `land-dev-doc-harvester`
*   `zelda`
*   `municipality-lookup`
*   `terrain-iq`
*   `stormwater-residential`
*   `autonomous-parcel-survey`
*   `rory-soil-analysis`
*   `arcgis-soil-suitability`
*   `property-comp-finder`
*   `demographic-intelligence`
*   `website-traffic-checker`
*   `builder-tract-feasibility`
*   `land-development-cost-estimator`
*   `rory-timber-valuation`
*   `institutional-underwriter`
*   `source-grounded-answering`
*   `county-deed-lead-hunterhtml`
*   `gws` CLI (for title document access)
*   `shadow_calculator_new_construction_estimator_v3.xlsx` (for financial calculations)

--- 

## References

[1] Property information and lead generation data sources. *Manus Knowledge Base*.
[2] `land-dev-doc-harvester` skill description.
[3] `stormwater-residential` skill description; `terrain-iq` skill description; `rory-soil-analysis` skill description.
[4] LLM comparable identification and data import criteria. *Manus Knowledge Base*.
[5] `builder-tract-feasibility` skill description.
[6] `rory-timber-valuation` skill description.
[7] `institutional-underwriter` skill description.
[8] AI operational guidelines for source-grounded answering. *Manus Knowledge Base*.
[9] `retail-gap-analysis.md` reference file.
