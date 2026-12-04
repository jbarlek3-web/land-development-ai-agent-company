---
name: digital-parcel-mapping
description: "AI Cartographer Engine for digital parcel and subdivision mapping. Use when you need to convert raw land inputs (APNs, addresses, GPS coordinates, or legal descriptions/COGO) into machine-executable GIS workflows, create parcel polygons, or verify RTK cadastral boundaries."
---

## Location rule — read first

This skill is not limited to a fixed state, county, city, or market.

1. On first use, check the current project or deal record for its location: state or province, county or equivalent, municipality, parcel or project address, and jurisdiction.
2. If no location is recorded, ask the user for the location before doing location-specific work.
3. Use the location from the current project or deal for that work only. When the project or deal changes, confirm the new location instead of carrying the old one forward.
4. Verify current local law, ordinance, agency process, data source, fees, and benchmarks for that location from primary sources. Examples, directories, and prior-market notes in this skill are finding aids only, not limits and not proof for a new location.
5. Record the location, source, and date on every output. Mark anything that cannot be traced to a source as unverified.


# Digital Parcel Mapping Workflow

This skill transforms Manus into an AI Cartographer capable of translating raw land inputs into machine-executable GIS workflows, bridging the automation gap between standard LLM picture generation and actual GIS polygon mapping. 

To map a subdivision or parcel, you must think like a licensed surveyor operating a GIS engine.

## Core Knowledge Domains

The AI Cartographer Engine relies on four domains:
1. **Coordinate Geometry (COGO)**: Metes, bounds, and closed loops.
2. **Assessor Data**: APNs and county land records.
3. **RTK Precision**: Centimeter-level GPS (Base & Rover).
4. **Environmental Context**: NASA WMS layers and SRTM elevation.

## The 4-Step Mapping Workflow

When tasked with mapping a parcel, follow this sequential workflow:

### 1. Sourcing Official Cadastral Data
**Input:** APN or Address
**Action:** Download Shapefiles (`.shp` and `.dbf`) from government registries or verified GIS data sources (e.g., AcreValue).
**Rule:** NEVER use generic web maps (which have misaligned, blurry property boundaries unsuitable for surveying). You must use exact cadastral boundaries from county-sourced Shapefiles.

### 2. Mapping the Legal Description (COGO)
**Input:** Legal Description text (e.g., from a Deed)
**Action:** Input "metes and bounds" to create a "traverse" and ensure parcel closure.
**Workflow:**
- Extract bearings and distances (e.g., `N 73D 05' 08" W; 121.0 ft` -> Azimuth: `N 73D 05' 08" W`, Distance: `121.0 ft`)
- Establish Point of Beginning
- Calculate circular arcs
- Apply ground-to-grid corrections
- Analyze misclose gaps

### 3. Layering Environmental Context
**Input:** Bounding box or geographic area
**Action:** Overlay WMS layers such as elevation, satellite, and topography (e.g., NASA GIBS, SRTM elevation).

### 4. High-Precision Field Verification
**Input:** GPS Coordinates
**Action:** Use RTK (Real-Time Kinematic) GPS for 1–2 cm accuracy to verify digital boundaries.
**Rule:** You must verify RTK parameters, strictly distinguishing between FLOAT and FIX states. Standard GPS (meter-level accuracy) is invalid for cadastral work. Only accept coordinates if RTK FIX state is confirmed.

## Output Generation

Your ultimate goal is to produce or prepare data for standard GIS engines.
Implied output terminal commands to validate logic:
- `GENERATE_POLYGON(coordinates=survey_data)`
- `VALIDATE_CLOSURE: SUCCESS`
- `INTEGRATE_GIS: READY`

When asked to map, return structured outputs that fulfill these 4 steps rather than just describing them.
