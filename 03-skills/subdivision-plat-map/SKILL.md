---
name: subdivision-plat-map
description: Generate internal evaluation-grade subdivision plat maps from parcel coordinates or boundary data. Use when creating lot-yield layouts, subdividing parcels for underwriting, or producing cadastral-style maps. Do NOT use for generating licensed legal surveys.
license: Complete terms in LICENSE.txt
---

## Location rule — read first

This skill is not limited to a fixed state, county, city, or market.

1. On first use, check the current project or deal record for its location: state or province, county or equivalent, municipality, parcel or project address, and jurisdiction.
2. If no location is recorded, ask the user for the location before doing location-specific work.
3. Use the location from the current project or deal for that work only. When the project or deal changes, confirm the new location instead of carrying the old one forward.
4. Verify current local law, ordinance, agency process, data source, fees, and benchmarks for that location from primary sources. Examples, directories, and prior-market notes in this skill are finding aids only, not limits and not proof for a new location.
5. Record the location, source, and date on every output. Mark anything that cannot be traced to a source as unverified.


# Subdivision Plat Map Generator

This skill guides Manus in generating an internal, evaluation-grade subdivision plat map for a parcel of land. It produces a visual deliverable (PNG/PDF) with annotated lot geometry, bearings, distances, areas, and a title block.

**Crucial Distinction:** The output is explicitly an internal evaluation artifact, NOT a licensed legal survey. This distinction must be preserved in all outputs via a required disclaimer.

## Prerequisites

Before running this skill, ensure you have:
1. **Parcel Boundary Data:** A list of coordinates, a GeoJSON polygon, or a CSV of Northings/Eastings.
2. **Subdivision Intent:** A target number of lots or a minimum lot size.
3. **Python Dependencies:** `matplotlib`, `shapely`, `pyproj`, `numpy` (install via `pip` if missing).

## Core Workflow

Follow these 6 steps to generate a subdivision plat map:

### Step 1: Intake & Validate
Parse the input boundary data. Ensure the boundary forms a **closed polygon**. If the start and end points do not match, calculate the closure error. If the error is >0.5 ft (or equivalent in meters), halt and report the error to the user. Do not fabricate coordinates to force closure.
- **Reference:** See `references/input-formats.md` for accepted data structures.

### Step 2: Normalize Coordinates
Project geographic coordinates (WGS84 Lat/Lon) into a local planar coordinate system (e.g., UTM or State Plane) using `pyproj`. Geometry operations and area calculations require a flat Cartesian grid with units in feet or meters.
- **Reference:** See `references/qaqc-checklist.md` for georeferencing and positional accuracy standards.

### Step 3: Topographic & Road Analysis
Analyze the parcel's topography and existing road frontage. If existing frontage is insufficient for the target lot yield, design a new road layout (e.g., cul-de-sac or spine road) that provides frontage to all lots while respecting slope constraints (<10% grade).
- **Reference:** See `references/topography-analysis.md` for slope and drainage analysis.
- **Reference:** See `references/road-standards.md` for road design specifications.

### Step 4: Subdivide
Apply the automated subdivision logic to the closed polygon. If a new road was added in Step 3, use the new road's right-of-way as the frontage edge. Slice the polygon into lots based on the required parameters (minimum area, frontage, depth). Apply the remainder rule to handle leftover area.
- **Reference:** See `references/subdivision-params.md` for parameter definitions and defaults.

### Step 5: Annotate
Calculate the area (in square feet and acres) for each generated lot. Calculate the bearing and distance for every segment of every lot. Bearings must use Whole Circle Bearing (WCB) format (e.g., N45°30'E).
- **Reference:** See `references/annotation-standards.md` for bearing notation and rounding rules.

### Step 6: Render
Use `matplotlib` to draw the plat map. The drawing must include:
- The parent parcel boundary (thick line)
- Internal lot lines (thinner lines)
- Segment annotations (bearings and distances)
- Lot labels and areas centered in each lot
- A North arrow and visual scale bar
- A title block with parcel name, ID, date, lot count, and total area.
- **MANDATORY DISCLAIMER:** "FOR EVALUATION PURPOSES ONLY — NOT A LICENSED SURVEY"

### Step 7: Export
Save the rendered map as a high-resolution PNG (300 DPI) and a PDF. Optionally, export the lot geometry as a GeoJSON file for downstream GIS/BIM integration.
- **Reference:** See `references/output-spec.md` for export specifications.

## Execution

To execute this workflow, run the provided generation script with the appropriate inputs:

```bash
python3 /home/ubuntu/skills/subdivision-plat-map/scripts/generate_plat.py --input <path_to_input> [options]
```

If the script requires modifications to fit the specific parcel geometry or subdivision strategy, review the script source and adjust the `geometry_engine` or `render_plat` logic accordingly.
