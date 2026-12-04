---
name: property-comp-finder
description: Find As-Is, Retail, and/or ARV comparable properties when given a subject property. Use for real estate valuation, comping properties, finding recently sold homes, and generating comparative market analysis (CMA) reports.
---

## Location rule — read first

This skill is not limited to a fixed state, county, city, or market.

1. On first use, check the current project or deal record for its location: state or province, county or equivalent, municipality, parcel or project address, and jurisdiction.
2. If no location is recorded, ask the user for the location before doing location-specific work.
3. Use the location from the current project or deal for that work only. When the project or deal changes, confirm the new location instead of carrying the old one forward.
4. Verify current local law, ordinance, agency process, data source, fees, and benchmarks for that location from primary sources. Examples, directories, and prior-market notes in this skill are finding aids only, not limits and not proof for a new location.
5. Record the location, source, and date on every output. Mark anything that cannot be traced to a source as unverified.


# Property Comp Finder

This skill provides a structured workflow for finding and analyzing real estate comparables (comps) to determine the As-Is, Retail, and/or After Repair Value (ARV) of a subject property.

## Overview

The goal is to produce a structured comp report with the top 3-5 comps per valuation type, including qualitative adjustments, a narrative summary for each comp, and a suggested value/price range.

## Supported Property Types

- Single-Family Homes (Houses)
- Land and Lots
- Duplexes, Triplexes, Quadplexes
- Condos and Townhomes

## Workflow

Follow these steps to generate a property comp report:

### 1. Gather Subject Property Information

The user will provide an address (or APN/Parcel ID for land/lots). They may also provide details like bed/bath count, square footage, lot size, year built, and condition.

If the user provides minimal information, use the `firecrawl` MCP tool to scrape local GIS, CAD, or tax assessor websites to fill in the missing property details.

### 2. Determine Comp Types

If the user specifies the type of comps they want (As-Is, Retail, ARV), focus on those. If they do not specify, you MUST provide all three types.

- **As-Is Value**: Used for quick cash sales on distressed properties, infill lots, or vacant land. Comps should be similar distressed properties.
- **Retail Value**: The price a home would likely sell for based on similar comps when neither the home nor seller are distressed. It does not need repairs to qualify for financing.
- **ARV (After Repair Value)**: The resale value after renovations or improvements. Comps should be fully renovated or new construction properties.

### 3. Search for Comparables

Use the `firecrawl` MCP tool to search Zillow, Redfin, and Realtor.com for recently sold properties that match the subject property.

**Perplexity Supplement**: Use `scripts/perplexity_search.py` with `--mode comps` to query Perplexity for "recently sold [property type] near [address] within [radius] in the last [timeframe]". This supplements the Firecrawl scraping to ensure no recent off-market or newly recorded sales are missed. Always include source citations from Perplexity results in the report.

**Search Criteria:**
- **Status**: ONLY use sold homes. Ignore active, pending, or contingent listings.
- **Property Type**: Must match the subject property exactly (e.g., only compare condos to condos).
- **Location**: Start within the same neighborhood or subdivision.
  - **Radius**: Start at 0.25–0.5 miles.
  - **Expansion**: Automatically expand if not enough comps are found.
  - **Max Radius**: 2 miles for urban areas, 25 miles for rural areas. For rural comps, include the distance from the subject property in the report.
- **Time Frame**: Start with homes sold in the last 3 months.
  - **Expansion**: Automatically expand in 3-month increments if needed.
  - **Max Time Frame**: 12 months (365 days).
- **Size**: Stay within ~300 square feet of the subject property's size.
- **Features**: Same number of bedrooms and bathrooms.
- **Garage/Parking**: Match the garage or parking type (e.g., no garage, carport attached, carport detached, 1-car garage, 2-car garage, 3-car garage, etc.).
- **Age**: Built around the same time (similar condition of major systems).

### 4. Select and Analyze the Best Comps

Select the top 3-5 comps for each required valuation type.

- **Review Photos**: Look closely at finishes, appliances, fixtures, and flooring.
- **Read Descriptions**: Check for hidden upgrades (e.g., new roof) or issues not visible in photos.
- **Location Nuances**: Consider factors like busy roads, cul-de-sacs, or proximity to transit.

### 5. Formulate Adjustments and Value

Make qualitative adjustments for each comp compared to the subject property (e.g., "Comp A is slightly superior due to a recently renovated kitchen"). Do not use strict dollar-per-square-foot adjustments unless requested.

Based on the adjusted comps, determine a suggested value or price range for the subject property.

### 6. Generate the Report

Produce a structured report using the template provided in `templates/comp_report_template.md`.

## Resources

- **`templates/comp_report_template.md`**: The required format for the final comp report.
- **`scripts/perplexity_search.py`**: Query Perplexity Sonar API for real-time comparable sales data.
