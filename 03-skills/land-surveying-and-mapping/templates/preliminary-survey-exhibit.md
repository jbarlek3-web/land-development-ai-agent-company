# Preliminary Survey Exhibit: {{APN_INPUT}}

## Project Information

- **Project Name**: Preliminary Site Assessment
- **Date**: {{CURRENT_DATE}}
- **Prepared For**: Underwriting & Feasibility Team
- **Prepared By**: Manus AI, Lead Spatial Data Engineer

## Subject Property Details

- **Assessor Parcel Number (APN)**: {{APN_INPUT}}
- **Legal Description**: (To be inserted from source data)
- **Approximate Location**: {{SITE_LOCATION}}

## Spatial Data Summary

| Metric | Value | Unit |
| :----- | :---- | :--- |
| **Calculated Area** | {{CALCULATED_AREA}} | Sq Ft / Acres |
| **Calculated Perimeter** | {{CALCULATED_PERIMETER}} | Feet |
| **Geometric Closure Status** | {{CLOSURE_STATUS}} | N/A |
| **Linear Misclosure** | {{LINEAR_MISCLOSURE}} | Feet |
| **Precision Ratio** | {{PRECISION_RATIO}} | 1:X |

## Coordinate Reference System (CRS)

- **Projection**: {{CRS_PROJECTION}}
- **Datum**: {{CRS_DATUM}}
- **Units**: {{CRS_UNITS}}

## Visual Exhibit

(Insert generated map image here, e.g., `![Preliminary Survey Map](/path/to/generated_map.png)`)

## Cadastral Annotations

(Example: Bearings and Distances for each segment)

| Segment | Bearing | Distance (ft) |
| :------ | :------ | :------------ |
| 1-2     | N 45° E | 150.00        |
| 2-3     | S 45° E | 100.00        |
| ...     | ...     | ...           |

## Disclaimers

**THIS IS A PRELIMINARY EXHIBIT FOR UNDERWRITING AND FEASIBILITY PURPOSES ONLY. IT IS NOT A LICENSED LEGAL SURVEY AND SHOULD NOT BE USED FOR PROPERTY CONVEYANCE, CONSTRUCTION STAKING, OR REGULATORY FILINGS. ALL DIMENSIONS AND BOUNDARIES ARE APPROXIMATE AND DERIVED FROM PUBLICLY AVAILABLE DATA SOURCES. A CERTIFIED LAND SURVEYOR MUST BE RETAINED FOR ANY LEGAL OR CONSTRUCTION-RELATED ACTIVITIES.**

## Data Sources

- Local County GIS / Tax Assessor Data ({{DATA_SOURCE_DATE}})
- USGS National Map (DEM/LiDAR)
- FEMA National Flood Hazard Layer
- (Other sources as applicable)
