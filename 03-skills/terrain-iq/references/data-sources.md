# Terrain IQ — Free Geospatial Data Sources

All sources below are free and require no API key unless noted.

## Elevation / Terrain

### AWS Terrarium (Primary)
- **URL:** `https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png`
- **Encoding:** Terrarium RGB — `elevation = (R×256 + G + B/256) − 32768` (meters)
- **Coverage:** Global
- **Max zoom:** 15
- **License:** Public domain / open data
- **CORS:** Supported
- **Notes:** Best free option for MapLibre `raster-dem` source. No rate limits documented.

### USGS 3DEP (High-Resolution US Only)
- **REST endpoint:** `https://elevation.nationalmap.gov/arcgis/rest/services/3DEPElevation/ImageServer`
- **Coverage:** Continental US, 1/3 arc-second (~10m) to 1m resolution
- **License:** Public domain (USGS)
- **Notes:** Use for point elevation queries via REST (`getSamples` operation). Not suitable as a
  MapLibre raster-dem source directly — use Terrarium for the map, 3DEP for precise point values.

---

## Satellite Imagery

### ESRI World Imagery (Primary — Free, No Key)
- **URL:** `https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}`
- **Note:** `{y}/{x}` order (not `{x}/{y}`) — ESRI uses row/column convention
- **Coverage:** Global, high resolution in populated areas
- **License:** Free for non-commercial and internal use; review ESRI terms for commercial deployment
- **Max zoom:** 19–23 depending on region
- **CORS:** Supported

### NASA GIBS (Alternative)
- **URL:** `https://gibs.earthdata.nasa.gov/wmts/epsg3857/best/MODIS_Terra_CorrectedReflectance_TrueColor/default/GoogleMapsCompatible_Level9/{z}/{y}/{x}.jpg`
- **Coverage:** Global daily imagery (lower resolution, good for large parcels)
- **License:** Public domain (NASA)

---

## Topographic / Contour

### USGS Shaded Relief (Hillshade)
- **URL:** `https://basemap.nationalmap.gov/arcgis/rest/services/USGSShadedReliefOnly/MapServer/tile/{z}/{y}/{x}`
- **Coverage:** Continental US
- **License:** Public domain (USGS)
- **Notes:** Best hillshade layer available free. Pairs well with Terrarium 3D terrain.

### USGS Topo (Contours + Labels)
- **URL:** `https://basemap.nationalmap.gov/arcgis/rest/services/USGSTopo/MapServer/tile/{z}/{y}/{x}`
- **Coverage:** Continental US
- **License:** Public domain (USGS)

### OpenTopoMap (Contour Lines)
- **URL:** `https://tile.opentopomap.org/{z}/{x}/{y}.png`
- **Coverage:** Global
- **License:** CC-BY-SA (OpenStreetMap data) — attribution required
- **Rate limit:** Reasonable use; add `User-Agent` header in fetch requests
- **Notes:** Good contour line detail at zoom 12–16.

---

## Base Vector Map

### OpenFreeMap (Primary — Free, No Key, High Quality)
- **Style URL:** `https://tiles.openfreemap.org/styles/liberty`
- **Coverage:** Global (OpenStreetMap data)
- **License:** Open Data Commons Open Database License (ODbL)
- **Notes:** Best free MapLibre style. Self-hosted infrastructure, no rate limits for reasonable use.
  Alternative styles: `bright`, `positron`.

### CartoCDN (Alternative)
- **Style URL:** `https://basemaps.cartocdn.com/gl/dark-matter-gl-style/style.json`
- **Notes:** Dark Matter style matches the the Human Owner Intelligence dark theme well. Free, no key.

---

## Geocoding (Address → Coordinates)

### Nominatim (OpenStreetMap)
- **Endpoint:** `https://nominatim.openstreetmap.org/search?q={address}&format=json&limit=1`
- **License:** Free, ODbL attribution required
- **Rate limit:** 1 request/second — add `User-Agent` header with app name
- **Notes:** Use for converting `situs_address` from `pilot_parcels` to lat/lng when centroid is missing.

---

## Usage Notes

1. **Attribution** — Display data source credits on the map or in the PDF report footer.
2. **Rate limits** — USGS and OpenTopoMap have informal rate limits; add 100ms delay between
   rapid tile requests in batch operations.
3. **CORS** — All sources above support CORS for browser-side fetching. If a source blocks CORS,
   proxy through the Express server at `/api/tiles/{source}/{z}/{x}/{y}`.
4. **Zoom levels** — For parcel-level analysis, zoom 14–16 provides the best balance of detail
   and tile availability across all sources.
