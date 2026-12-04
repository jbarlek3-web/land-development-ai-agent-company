---
name: arcgis-soil-suitability
description: "Integrate live ArcGIS parcel data with engineering-grade soil suitability modeling. Use when: connecting to municipal ArcGIS REST services, performing soil feasibility analysis, or generating suitability scores for real estate development."
---

## Location rule — read first

This skill is not limited to a fixed state, county, city, or market.

1. On first use, check the current project or deal record for its location: state or province, county or equivalent, municipality, parcel or project address, and jurisdiction.
2. If no location is recorded, ask the user for the location before doing location-specific work.
3. Use the location from the current project or deal for that work only. When the project or deal changes, confirm the new location instead of carrying the old one forward.
4. Verify current local law, ordinance, agency process, data source, fees, and benchmarks for that location from primary sources. Examples, directories, and prior-market notes in this skill are finding aids only, not limits and not proof for a new location.
5. Record the location, source, and date on every output. Mark anything that cannot be traced to a source as unverified.


# ArcGIS Soil Suitability Integration

This skill provides a standardized workflow for integrating live municipal geospatial data with soil suitability modeling to enhance real estate underwriting and feasibility analysis.

## Core Workflow

1.  **Identify ArcGIS Service**: Locate the target county's ArcGIS REST MapServer URL (e.g., `.../Landrecords_Service/MapServer`).
2.  **Map Parcel Fields**: Identify the field names for APN (Parcel ID), Owner, Address, and Acreage from the layer metadata.
3.  **Identify Soil Layer**: Locate the municipal soil layer (often named "Soils" or "SSURGO") and its REST endpoint.
4.  **Perform Spatial Intersection**: For a given parcel, query the soils layer using the parcel's centroid or a point within its boundary.
5.  **Categorize Soil**: Map the returned soil MUID or description to a standard engineering category (Loam, Clay, Sand/Gravel, Silt, Peat, Rock) using `references/soil_mapping.md`.
6.  **Apply Suitability Model**: Use `references/suitability_model.md` to generate foundation recommendations, cost adjustments, and asset-specific suitability scores.

## Implementation Patterns

### Backend Service Structure
Follow the pattern established in the the Human Owner Intelligence Platform:
- **Client**: `arcgis.client.ts` handles the raw REST requests using `axios`.
- **Types**: `arcgis.types.ts` defines the municipal-to-platform field mapping.
- **Service**: `arcgis.service.ts` orchestrates the parcel query followed by the soil enrichment query.
- **Logic**: `soil-model.types.ts` contains the constants and scoring logic from the suitability model.

### Frontend Integration
- Provide a dedicated search interface (e.g., `YorkParcelSearch.tsx`) that displays:
  - Live parcel metadata.
  - Soil category and drainage rating.
  - Foundation recommendations and cost impact percentages.
  - Asset-type suitability scorecards (1-10).

## Bundled Resources

- **`scripts/query_arcgis.py`**: A Python utility for testing ArcGIS point-in-polygon queries.
- **`references/suitability_model.md`**: The engineering parameters and scoring matrix for the suitability model.
- **`references/soil_mapping.md`**: Guidelines for mapping municipal soil descriptions to model categories.

## Best Practices
- **Production-Grade Errors**: Always handle service timeouts and missing layer IDs gracefully. Fall back to the "GIS Hub" link if direct integration fails.
- **Type Safety**: Use TypeScript interfaces for all ArcGIS attribute payloads.
- **Spatial Precision**: Use `outSR=4326` (WGS84) for consistent coordinate handling across web and desktop applications.
- **Auditability**: Log all external service queries to track data usage and performance.
