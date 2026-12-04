---
name: institutional-hbu-underwriter
description: End-to-end institutional Highest and Best Use (HBU) underwriting engine. Use when performing institutional-grade land and commercial property analysis, municipal zoning/setback/parking/traffic/stormwater compliance checks, multi-scenario financial modeling, comparative risk-adjusted sensitivity analysis, and dynamic Excel underwriting export.
---

## Location rule — read first

This skill is not limited to a fixed state, county, city, or market.

1. On first use, check the current project or deal record for its location: state or province, county or equivalent, municipality, parcel or project address, and jurisdiction.
2. If no location is recorded, ask the user for the location before doing location-specific work.
3. Use the location from the current project or deal for that work only. When the project or deal changes, confirm the new location instead of carrying the old one forward.
4. Verify current local law, ordinance, agency process, data source, fees, and benchmarks for that location from primary sources. Examples, directories, and prior-market notes in this skill are finding aids only, not limits and not proof for a new location.
5. Record the location, source, and date on every output. Mark anything that cannot be traced to a source as unverified.


# Institutional HBU Underwriter

## Overview

The **Institutional HBU Underwriter** skill provides a rigorous, standardized workflow for evaluating commercial and land parcels. It combines municipal code compliance (zoning, parking, setbacks, traffic impact, and PA DEP stormwater/NPDES regulations), demographic intelligence, extensive financial pro formas for the top two development scenarios, comparative risk sensitivity analysis, and automated dynamic Excel generation.

## Core Capabilities

1. **Municipal & Environmental Compliance**: Verifies setbacks, lot coverage, parking requirements (Article 8), traffic impact thresholds (TIS), ingress/egress, clear sight triangles, and PA DEP Chapter 102/NPDES stormwater mandates.
2. **Demographic Intelligence**: Pulls population, median age, and household income distributions to justify highest and best use selection.
3. **Dual-Scenario Financial Modeling**: Builds 5-year pro formas for the top two competing scenarios, calculating NOI, IRR, NPV, and equity multiples.
4. **Comparative Sensitivity Analysis**: Stress-tests scenarios across varying construction cost inflation (-10% to +20%) and interest rate/supplied-model return rate shifts (-1% to +2% delta) to establish downside protection.
5. **Dynamic Excel Export**: Automatically generates a professional, multi-tab Excel workbook (`.xlsx`) containing executive summaries, pro formas, and cross-tabulated sensitivity matrices.

## Execution Workflow

When invoked, execute the following phases:
1. **Baseline & Zoning Check**: Extract parcel data, verify zoning district, setbacks, maximum lot coverage, and parking stalls.
2. **Infrastructure & Environmental Screening**: Evaluate traffic generation against local TIS thresholds (e.g., >250 ADT) and stormwater peak rate/volume controls (e.g., PA DEP PAG-02 NPDES).
3. **Demographic & Market Analysis**: Assess trade-area median income, purchasing power, and competitive lease rates.
4. **Scenario Underwriting & Modeling**: Model the top two competing uses over a 5-year hold.
5. **Comparative Sensitivity & Risk Analysis**: Run cross-tabulated sensitivity matrices for IRR and NPV under cost and rate shocks.
6. **Deliverables Assembly**: Compile a source-grounded Markdown investment memorandum and generate the interactive Excel workbook using bundled scripts.
