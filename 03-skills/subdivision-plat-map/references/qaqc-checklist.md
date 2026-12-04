# QA/QC Checklist

Before generating the final plat map, the following Quality Assurance / Quality Control checks must be satisfied.

## 1. Geometric Closure
- **Requirement:** The boundary geometry must be completely closed.
- **Validation:** The distance between the first and last coordinate points must be ≤ 0.5 feet (or 0.15 meters).
- **Failure Action:** Halt execution. Report the closure gap vector to the user. Do not "snap" or fabricate coordinates to force closure without explicit user consent.

## 2. Positional Accuracy (Georeferencing)
- **Requirement:** WGS84 geographic coordinates must be reduced to orthometric/planar local coordinates before drafting.
- **Validation:** Ensure the geometry engine uses `pyproj` to project WGS84 `(lon, lat)` to a local UTM zone or State Plane coordinate system.
- **Failure Action:** If the coordinate system cannot be determined, default to the appropriate UTM zone based on the centroid longitude. Do not calculate areas or distances using raw decimal degrees.

## 3. Correct Layering / Styling
- **Requirement:** The visual output must clearly distinguish between different features.
- **Validation:**
  - Parent Parcel Boundary: Thick, solid line (e.g., `linewidth=2.5`, color: black).
  - Internal Lot Lines: Thinner, solid line (e.g., `linewidth=1.0`, color: dark gray).
  - Road Frontage / Right of Way: Dashed or distinct color (e.g., blue).
  - Text Annotations: Legible font size, avoiding overlap where possible.

## 4. Analog Consistency
- **Requirement:** The calculated total area must match the sum of the subdivided lot areas (plus any remainder/road dedication).
- **Validation:** `abs(Total_Area - Sum(Lot_Areas)) < 1.0 sq ft`.
- **Failure Action:** If there is a discrepancy, check the remainder distribution logic.
