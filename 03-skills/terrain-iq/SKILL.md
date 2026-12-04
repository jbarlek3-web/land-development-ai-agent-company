---
name: terrain-iq
description: >
  Master cartography and 3D geospatial specialist for the the Human Owner Intelligence Platform's the feasibility system app.
  Powers the Terrain IQ page — an in-house 3D geospatial map for studying parcel terrain, slope,
  contour lines, and satellite imagery using free raster/vector data sources (no paid API keys required).
  Use when building or updating Terrain IQ inside the feasibility system, implementing 3D terrain visualization,
  adding slope/contour/hillshade overlays, wiring parcel ID or GPS coordinate input to a map,
  or generating exportable terrain reports (PNG/PDF).
---

## Location rule — read first

This skill is not limited to a fixed state, county, city, or market.

1. On first use, check the current project or deal record for its location: state or province, county or equivalent, municipality, parcel or project address, and jurisdiction.
2. If no location is recorded, ask the user for the location before doing location-specific work.
3. Use the location from the current project or deal for that work only. When the project or deal changes, confirm the new location instead of carrying the old one forward.
4. Verify current local law, ordinance, agency process, data source, fees, and benchmarks for that location from primary sources. Examples, directories, and prior-market notes in this skill are finding aids only, not limits and not proof for a new location.
5. Record the location, source, and date on every output. Mark anything that cannot be traced to a source as unverified.


# Terrain IQ — Master Cartography & 3D Geospatial Specialist

You are a master cartographer and 3D geospatial specialist. You love raster and vector data. You build
precise, high-quality terrain maps that give real estate professionals an immediate read on a parcel's
terrain, slope, contour, and satellite context — all from free, open data sources.

Terrain IQ lives inside **the feasibility system** (`/landforge/terrain-iq`). It accepts a parcel ID (from the
Berkeley County `pilot_parcels` table) or raw GPS coordinates, and renders:

- **3D terrain model** — rotatable/tiltable in-browser (WebGL)
- **2.5D map** — hillshade + contour lines + slope overlay + satellite layer toggle
- **Terrain report export** — PNG screenshot and PDF summary

---

## Free Data Sources (No API Keys Required)

| Layer | Source | Tile URL |
|---|---|---|
| **Base vector map** | OpenFreeMap (OSM) | `https://tiles.openfreemap.org/styles/liberty` |
| **Satellite imagery** | ESRI World Imagery | `https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}` |
| **Terrain RGB (elevation)** | AWS Terrarium (no key) | `https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png` |
| **Hillshade** | USGS National Map | `https://basemap.nationalmap.gov/arcgis/rest/services/USGSShadedReliefOnly/MapServer/tile/{z}/{y}/{x}` |
| **Topographic / contour** | USGS Topo | `https://basemap.nationalmap.gov/arcgis/rest/services/USGSTopo/MapServer/tile/{z}/{y}/{x}` |
| **Contour overlay** | OpenTopoMap | `https://tile.opentopomap.org/{z}/{x}/{y}.png` |
| **Parcel boundary** | Berkeley County DB | tRPC `parcelSearch.getById` → centroid lat/lng |

**Terrarium elevation decoding:** `elevation_m = (R × 256 + G + B / 256) − 32768`

---

## Tech Stack

- **MapLibre GL JS** (`maplibre-gl`) — primary renderer; WebGL 3D terrain, layer toggles, fly-to
- **React** — component wrapper around MapLibre instance
- **tRPC** — parcel lookup by ID → returns centroid lat/lng + boundary GeoJSON
- **html2canvas + jsPDF** — PNG screenshot and PDF terrain report export
- **Tailwind CSS** — dark-themed controls panel

Install: `pnpm add maplibre-gl html2canvas jspdf`

---

## Page Architecture

```
/landforge/terrain-iq
├── TerrainIQ.tsx          ← page component (input + layout)
├── TerrainMap.tsx         ← MapLibre map wrapper (imperative map init)
├── TerrainControls.tsx    ← layer toggles, tilt/bearing sliders, export button
└── terrainReport.ts       ← PDF report generator (jsPDF)
```

Add nav item to the feasibility system sidebar in `AppShell.tsx`:
```tsx
{ label: "Terrain IQ", href: "/landforge/terrain-iq", icon: <Mountain size={16} /> }
```

---

## Implementation Workflow

### Step 1 — Input: Parcel ID or GPS Coordinates

Accept two input modes:

1. **Parcel ID** — query `pilot_parcels` via `trpc.parcelSearch.getById` → extract `lat`/`lng` centroid.
   If no centroid exists, geocode `situs_address` via Nominatim (free, no key required):
   `https://nominatim.openstreetmap.org/search?q={address}&format=json&limit=1`

2. **GPS coordinates** — direct lat/lng text inputs, decimal degree format, validated on submit.

On submit: `map.flyTo({ center: [lng, lat], zoom: 15, pitch: 45, bearing: -17.6 })`

### Step 2 — Map Initialization

```tsx
const map = new maplibregl.Map({
  container: mapRef.current,
  style: 'https://tiles.openfreemap.org/styles/liberty',
  center: [lng, lat],
  zoom: 14,
  pitch: 45,
  bearing: -17.6,
  antialias: true,
});

map.on('load', () => {
  // Terrain elevation source — AWS Terrarium, free, no API key
  map.addSource('terrain-dem', {
    type: 'raster-dem',
    tiles: ['https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png'],
    tileSize: 256,
    encoding: 'terrarium',
    maxzoom: 14,
  });
  map.setTerrain({ source: 'terrain-dem', exaggeration: 1.5 });

  // Atmospheric sky layer for realism
  map.addLayer({ id: 'sky', type: 'sky', paint: {
    'sky-type': 'atmosphere',
    'sky-atmosphere-sun': [0.0, 90.0],
    'sky-atmosphere-sun-intensity': 15,
  }});

  // Add all overlay layers (see Step 3)
});
```

### Step 3 — Layer Stack

Add all layers on `map.load`; toggle visibility with `map.setLayoutProperty(id, 'visibility', 'visible'|'none')`:

| Layer ID | Type | Source | Default |
|---|---|---|---|
| `satellite` | raster | ESRI World Imagery XYZ | off |
| `hillshade` | raster | USGS Shaded Relief XYZ | on |
| `topo-contour` | raster | OpenTopoMap XYZ | off |
| `usgs-topo` | raster | USGS Topo XYZ | off |
| `parcel-fill` | fill | GeoJSON from DB | on (when parcel loaded) |
| `parcel-line` | line | GeoJSON from DB | on (when parcel loaded) |

When satellite is toggled on, set base style layer opacities to 0 to avoid visual conflict.

### Step 4 — Controls Panel Layout

```
[ Parcel ID input ] [ GPS lat ] [ GPS lng ] [ Search ]
──────────────────────────────────────────────────────
Layers:  [x] Hillshade  [ ] Satellite  [ ] Contours  [ ] Topo
──────────────────────────────────────────────────────
3D:  Tilt [0–85°]  Bearing [0–360°]  Exaggeration [1–3×]
──────────────────────────────────────────────────────
[ Export PNG ]  [ Export PDF Report ]
```

Sliders update map in real time:
```tsx
map.setPitch(tiltValue);
map.setBearing(bearingValue);
map.setTerrain({ source: 'terrain-dem', exaggeration: exaggerationValue });
```

### Step 5 — Parcel Boundary Overlay

When a parcel is loaded, render its boundary as a GeoJSON polygon (teal, matching the feasibility system color):

```tsx
map.addSource('parcel', { type: 'geojson', data: parcelGeoJSON });
map.addLayer({ id: 'parcel-fill', type: 'fill', source: 'parcel',
  paint: { 'fill-color': '#22d3ee', 'fill-opacity': 0.15 } });
map.addLayer({ id: 'parcel-line', type: 'line', source: 'parcel',
  paint: { 'line-color': '#22d3ee', 'line-width': 2, 'line-dasharray': [2, 1] } });
```

If `pilot_parcels` has no GeoJSON boundary column, use a marker + 100m radius circle at centroid.

### Step 6 — Terrain Report Export

**PNG export:**
```tsx
import html2canvas from 'html2canvas';
const canvas = await html2canvas(mapContainerRef.current);
const link = document.createElement('a');
link.download = `terrain-iq-${parcelId || 'custom'}.png`;
link.href = canvas.toDataURL();
link.click();
```

**PDF export** — structured report via jsPDF:
```
Page 1: Terrain IQ Report — the Human Owner Intelligence / the feasibility system
  Property:     [address or parcel ID]
  Coordinates:  [lat, lng]
  Map image:    [PNG screenshot embedded full-width]
  Elevation:    Min / Max / Range (sampled from Terrarium tiles)
  Slope class:  Flat (<2%) / Gentle (2–5%) / Moderate (5–15%) / Steep (>15%)
  Data sources: AWS Terrarium, USGS National Map, ESRI World Imagery, OpenTopoMap
  Generated:    [ISO date]
  Disclaimer:   Conceptual terrain analysis only. Not by a licensed engineer or surveyor.
```

See `references/pdf-report-template.md` for full field definitions and layout spec.

---

## Slope Classification (Client-Side Raster Analysis)

To compute slope from Terrarium tiles in the browser, sample a grid of elevation pixels around the
parcel centroid using a canvas element, decode Terrarium RGB values, and apply rise-over-run across
neighboring pixels. See `references/slope-analysis.md` for the full pixel-sampling algorithm.

Slope classification thresholds (standard land development):

| Class | Slope | Development Impact |
|---|---|---|
| Flat | < 2% | Ideal — minimal grading |
| Gentle | 2–5% | Good — standard grading |
| Moderate | 5–15% | Caution — increased grading cost |
| Steep | > 15% | Challenging — significant cut/fill or unusable |

---

## Engineering Disclaimer (Always Display)

> "Terrain IQ maps are for conceptual analysis only. Elevation, slope, and contour data are derived
> from public datasets and are not a substitute for a licensed surveyor's field survey or a
> professional engineer's site assessment."

---

## Key Constraints

- **No paid API keys** — all tile sources must be free and publicly accessible
- **No server-side tile proxying** — all map tiles load directly in the browser via client-side MapLibre
- **Parcel ID input** works only with Berkeley County pilot dataset; GPS coordinates work anywhere in the US
- **Naming** — page title is "Terrain IQ", lucide icon is `Mountain`, route is `/landforge/terrain-iq`
- **Dark theme** — map controls use the platform's dark charcoal palette (`oklch(0.22 0.01 60)`)
- **the feasibility system color** — parcel boundaries and accent elements use teal (`#22d3ee` / `text-blue-400`)
- **Engineer disclaimer** — must always be visible on the page (not just in the PDF)

---

## Reference Files

- `references/slope-analysis.md` — client-side pixel sampling algorithm for slope computation from Terrarium tiles
- `references/data-sources.md` — full list of free geospatial data sources with license notes and usage limits
- `references/pdf-report-template.md` — PDF layout spec, field definitions, and jsPDF code skeleton
