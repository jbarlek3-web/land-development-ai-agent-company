---
name: land-development-cost-estimator
description: Estimate the development costs for raw land to finished lot. Use for real estate development, subdivision planning, financial modeling, and estimating site work, infrastructure, and utility costs based on location.
---

## Location rule — read first

This skill is not limited to a fixed state, county, city, or market.

1. On first use, check the current project or deal record for its location: state or province, county or equivalent, municipality, parcel or project address, and jurisdiction.
2. If no location is recorded, ask the user for the location before doing location-specific work.
3. Use the location from the current project or deal for that work only. When the project or deal changes, confirm the new location instead of carrying the old one forward.
4. Verify current local law, ordinance, agency process, data source, fees, and benchmarks for that location from primary sources. Examples, directories, and prior-market notes in this skill are finding aids only, not limits and not proof for a new location.
5. Record the location, source, and date on every output. Mark anything that cannot be traced to a source as unverified.


# Land Development Cost Estimator

This skill provides a structured workflow for estimating the total development costs required to transform raw land into finished, buildable lots for a subdivision.

## Overview

The goal is to produce a structured cost report with a detailed breakdown of all development line items, a total estimated cost range, and an assessment of existing infrastructure capacity. The output is designed to feed directly into financial models.

## Workflow

Follow these steps to generate a land development cost estimate:

### 1. Resolve Location and Property Details

The user will provide the subject property location (GPS coordinates, APN, parcel ID, or full address), total acreage, and desired finished lot count.

- **Determine City**: Identify the specific city or municipality. If unavailable, fall back to the ZIP code or county.
- **Verify Details**: Use the `firecrawl` MCP tool to scrape local GIS or tax assessor websites to confirm the property boundaries, acreage, and current zoning if not provided.

### 2. Assess Existing Infrastructure Capacity

Use `firecrawl` to research the existing municipal infrastructure near the subject property.

- **Sewer**: Check municipal utility plans, capital improvement plans, or local engineering reports to determine if municipal sewer is available and if existing pipes have the capacity for the planned subdivision. If sewer is NOT available, the estimate MUST account for septic systems and the cost of percolation (perk) tests for each lot.
- **Water**: Confirm municipal water availability and capacity. If municipal water is NOT available, the estimate MUST account for well installation for each lot.
- **Upgrades**: If existing infrastructure is undersized (e.g., 2-inch pipes that need to be replaced with larger mains), note this as a required upgrade cost.
- **Other Utilities**: Confirm the availability and proximity of electrical and gas lines.

### 3. Assess Site Conditions and Regulatory Constraints

Use `firecrawl` to research the local zoning ordinance, building codes, and site-specific conditions.

- **Setbacks & Buildable Area**: Determine the required front, side, and rear setbacks for each lot. Calculate the buildable area per lot after setbacks are applied.
- **Building Codes**: Identify any local building code requirements that affect development (e.g., fire separation, minimum lot width, minimum dwelling size, flood zone requirements).
- **Slope Analysis**: If the terrain is hilly or uneven, assess the contour and grade of the lots. Steep slopes may require retaining walls, additional grading, or may restrict buildable areas. Note any lots that may be unbuildable due to excessive slope.
- **Restrictions & Constraints**: Research any additional restrictions such as easements, deed restrictions, HOA covenants, wetland buffers, floodplain designations, tree preservation ordinances, historical preservation zones, or utility right-of-way corridors.

### 4. Research Location-Specific Costs

Perform a deep search for average land development and site work costs specific to the project's location (city, ZIP, or region).

- **Sources to Scrape**:
  - Municipal fee schedules (for permits, impact fees, utility tap fees)
  - Local contractor pricing or regional cost indices
  - Engimarket Construction Cost Estimator (https://construction-cost-estimator-zip-code.engimarket.com/)
  - RS Means, ProEst, or similar construction cost databases
- **Dynamic Pricing**: Do not use hardcoded national averages unless local data is completely unavailable. Adjust for the local cost of living and regional material/labor rates.

### 5. Calculate Cost Categories

Estimate costs for all applicable development stages. Calculate both the total project cost and the per-lot cost.

**Required Categories:**
- **Site Assessment & Planning**: Surveys, environmental assessments, soil/perk testing, slope analysis, engineering, and architectural design.
- **Permitting & Fees**: Building permits, municipal impact fees, zoning fees, and plat recording.
- **Land Clearing & Demolition**: Removing vegetation, trees, rocks, and any existing structures.
- **Grading & Earthwork**: Rough and fine grading, cut and fill, retaining walls (if slope requires), erosion and sediment control (e.g., silt fences).
- **Road & Access Construction**: Paving, curb and gutter, sidewalks, and driveways.
- **Stormwater Management**: Retention/detention ponds, storm drains, and swales.
- **Utility Infrastructure**: Water and sewer connections (or well and septic if municipal services are unavailable), electrical and gas extensions, and any required capacity upgrades (e.g., upsizing mains).
- **Landscaping & Final Grading**: Topsoil, seeding, and basic landscaping.
- **Professional Services**: Construction management, civil engineering, and legal fees.

### 6. Generate the Report

Produce a structured report using the template provided in `templates/cost_estimate_template.md`.

- **Disclaimer**: MUST include the disclaimer that estimates are based on averages for the project's location and are intended for financial modeling purposes.

## Resources

- **`templates/cost_estimate_template.md`**: The required format for the final cost estimate report.
