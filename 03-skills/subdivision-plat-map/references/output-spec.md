# Output Specifications

The `subdivision-plat-map` skill generates multiple output formats to support different stages of the evaluation pipeline.

## 1. PNG Export (Visual Deliverable)
- **Format:** `.png`
- **Resolution:** 300 DPI (print quality).
- **Dimensions:** Standard ANSI architectural sizes, defaulting to Arch C (18" x 24") or Arch D (24" x 36") depending on the parcel scale.
- **Use Case:** Direct embedding into evaluation reports, slide decks, or web applications.

## 2. PDF Export (Document Deliverable)
- **Format:** `.pdf`
- **Vector Graphics:** The PDF must preserve vector geometry for infinite zooming without pixelation.
- **Use Case:** Sharing with stakeholders, printing, or attaching to a deal record.

## 3. GeoJSON Export (Data Deliverable - Optional)
- **Format:** `.geojson`
- **Structure:** A `FeatureCollection` where each `Feature` is a subdivided lot `Polygon`.
- **Properties:** Each feature must include `lot_number`, `area_sqft`, `area_acres`, and `frontage_ft`.
- **Coordinate System:** Must be re-projected back to WGS84 (EPSG:4326) `[longitude, latitude]` for universal GIS compatibility.
- **Use Case:** Importing the subdivided lots into external GIS platforms, web maps, or digital twin environments.
