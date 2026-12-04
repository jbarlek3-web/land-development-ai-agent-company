# Input Formats

The `subdivision-plat-map` skill accepts parcel boundary data in the following formats. All inputs must resolve to a single, closed exterior polygon.

## 1. GeoJSON (Preferred)
A standard GeoJSON `Feature` or `FeatureCollection` containing a `Polygon` or `MultiPolygon`.
- If `MultiPolygon`, the skill will use the largest polygon by area and ignore the rest (unless instructed otherwise).
- Coordinates must be in WGS84 (EPSG:4326) `[longitude, latitude]`.

```json
{
  "type": "Feature",
  "geometry": {
    "type": "Polygon",
    "coordinates": [
      [
        [-122.4194, 37.7749],
        [-122.4194, 37.7750],
        [-122.4193, 37.7750],
        [-122.4193, 37.7749],
        [-122.4194, 37.7749]
      ]
    ]
  }
}
```

## 2. CSV (Northings & Eastings)
A comma-separated values file representing local planar coordinates.
- Must contain headers: `Northing`, `Easting`.
- Optional headers: `Label`, `Elevation`.
- Units must be consistent (feet or meters).

```csv
Northing,Easting,Label
1000.0,5000.0,PT1
1200.0,5000.0,PT2
1200.0,5200.0,PT3
1000.0,5200.0,PT4
1000.0,5000.0,PT1
```

## 3. Coordinate List (Python)
A direct list of tuples `[(x, y), ...]` passed to the geometry engine.
- Must specify whether coordinates are geographic `(lon, lat)` or projected `(x, y)`.
- Must specify the unit if projected.

## Pre-requisite Check: Closure
Regardless of input format, the geometry engine will verify that the first and last coordinates are identical (or within a 0.5 ft tolerance). If they do not match, the polygon is not closed, and the subdivision logic will fail.
