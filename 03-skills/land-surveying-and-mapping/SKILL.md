---
name: land-surveying-and-mapping
description: Preliminary land surveying, parcel reconstruction, and survey exhibit generation using GIS, CAD, LiDAR, and other public spatial data sources. Use for building internal survey-style maps from parcel IDs, deeds, coordinates, or site locations; assembling topo/boundary source packages; drafting CAD/GIS-ready survey exhibits; and preparing survey deliverables that require strict source provenance, CRS handling, and closure checks.
---

## Location rule — read first

This skill is not limited to a fixed state, county, city, or market.

1. On first use, check the current project or deal record for its location: state or province, county or equivalent, municipality, parcel or project address, and jurisdiction.
2. If no location is recorded, ask the user for the location before doing location-specific work.
3. Use the location from the current project or deal for that work only. When the project or deal changes, confirm the new location instead of carrying the old one forward.
4. Verify current local law, ordinance, agency process, data source, fees, and benchmarks for that location from primary sources. Examples, directories, and prior-market notes in this skill are finding aids only, not limits and not proof for a new location.
5. Record the location, source, and date on every output. Mark anything that cannot be traced to a source as unverified.


# Land Surveying and Mapping Skill

This skill provides a professional workflow for creating preliminary land surveys, parcel reconstructions, and topographic exhibits using public and digital data sources. It bridges the gap between raw field/GIS data and engineering-grade spatial deliverables, with a strong emphasis on geometric integrity and clear disclaimers for non-legal use.

## Core Workflow: APN-Driven Preliminary Survey Generation

To ensure accuracy and professional standards, follow this phased pipeline for every surveying task, starting with an Assessor Parcel Number (APN) or deed information.

### 1. Data Acquisition & Source Identification
Begin by identifying the subject property and surrounding context using the most reliable public data sources available. Prioritize local county GIS for parcel boundaries and federal sources for topography and imagery.

-   **Parcel Reference**: Use APN or address to retrieve the primary parcel polygon from the local tax assessor or GIS portal.
-   **Deed Information**: If available, extract metes and bounds descriptions from recorded deeds.
-   **Topography**: Pull 1-foot or 2-foot contours, Digital Elevation Models (DEMs), and LiDAR data from USGS The National Map or state-level portals.
-   **Contextual Layers**: Overlay FEMA flood zones, USDA soil data, and recent orthophotos to provide a complete site picture.

*Reference: `references/cadastral-standards.md` for historical unit conversions and bearing translations.*

### 2. Coordinate Normalization & Georeferencing
Normalize the acquired data into a consistent project environment. This stage focuses on technical integrity and geometric precision.

-   **Coordinate Transformation**: Translate WGS84 geographic coordinates (Lat/Lon) into a local orthometric planar grid (Northing/Easting/Height), typically a State Plane or UTM zone.
-   **Unit Conversion**: Convert historical units (e.g., links, rods, chains, varas) to modern US Survey Feet.
-   **Georeferencing**: If working with scanned historical plats, georeference the raster image to align with known real-world coordinates.

*Reference: `references/coordinate-systems.md` for CRS principles and georeferencing workflows.*

### 3. Boundary Plotting & Polyline Generation (COGO)
Construct the parcel geometry using precise mathematical inputs rather than manual digitization. This involves plotting metes and bounds or APN-derived coordinates.

-   **COGO Input**: Plot bearings and distances from deed descriptions or transformed APN coordinates sequentially.
-   **Polyline Generation**: Execute automated polyline functions to connect nodes sequentially.
-   **Geometric Closure**: Every parcel boundary must be a closed polygon. The final point must snap to the first point.
-   **Area & Perimeter Calculation**: Compute the total area (Sq Ft / Acres) and perimeter (Feet) of the closed polygon.

*Script: `scripts/geometry_engine.py` provides functions for bearing conversion, latitude/departure calculation, closure checking, and area computation.*

### 4. Quality Assurance & Validation
Before finalizing the deliverable, perform a rigorous QA check to ensure the map meets professional standards for preliminary engineering and underwriting.

-   **Closure Check**: Confirm the parcel polyline is closed and the area is accurate.
-   **Inverse Variance**: Verify that the difference between inversed coordinate distances and annotated distances does not exceed `<0.01 feet`.
-   **Bearing Variance**: Ensure the difference between inversed bearings and annotated bearings does not exceed `<0.01 seconds`.
-   **CRS Documentation**: Explicitly state the CRS, horizontal datum, vertical datum, and unit system (e.g., US Survey Feet).
-   **Provenance Logging**: Document the source and date for every data layer used in the exhibit.

*Reference: `references/validation-protocols.md` for detailed misclosure calculations and adjustment methods.*

### 5. Deliverable Generation: Preliminary Survey Exhibit
Produce the final exhibit in formats suitable for the user's needs, ensuring all necessary metadata and disclaimers are present. The output is a professional, scaled, and annotated preliminary survey map.

-   **Visual Exhibits**: Include a north arrow, graphic scale bar, legend, and professional title block. Standard output format is a 24x36 blueprint sheet with 0.5-inch margins and a 3-inch left binding margin.
-   **Cadastral Annotations**: Auto-annotate the drafted geometry with calculated bearings and distances for every polyline segment.
-   **CAD Layering**: Use disciplined CAD layer conventions (e.g., `Boundary` (White/Solid), `Centerline` (Green/Dash), `Right of Way` (Red)).
-   **Legal Disclaimer**: Always include a clear statement that the map is a preliminary exhibit and not a licensed legal survey unless specifically certified.

*Template: `templates/preliminary-survey-exhibit.md` provides a structured markdown template for the final output.*

## Key Principles

| Principle | Implementation |
| :--- | :--- |
| **Source Provenance** | Never use geometry without knowing and documenting its source. |
| **CRS Fidelity** | Treat the Coordinate Reference System as the foundation of the map. |
| **Geometric Closure** | A parcel is not a parcel unless its boundary is closed. |
| **Professional Caveats** | Clearly distinguish between preliminary data-based maps and certified legal surveys. |
| **Programmatic Validation** | Implement automated checks for data quality and geometric integrity. |

## Deliverable Types

-   **Preliminary Survey Exhibit**: A combined map showing boundaries, topography, and site context for planning and underwriting.
-   **Parcel Reconstruction**: A high-precision drafting of a parcel based on recorded deed calls or plat maps.
-   **Topographic Base Map**: A focused elevation map using LiDAR or contour data for engineering design.
-   **Digital Twin Base**: A georeferenced spatial package prepared for integration into 3D models or GIS platforms.
