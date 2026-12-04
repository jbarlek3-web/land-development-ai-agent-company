# Coordinate Systems and Georeferencing

This document details the principles of Coordinate Reference Systems (CRS) and georeferencing techniques essential for accurate spatial data handling in surveying and mapping.

## Coordinate Reference Systems (CRS)

- **Geographic Coordinate Systems (GCS)**: Represent coordinates in decimal degrees (e.g., WGS 84 / EPSG:4326). These distort linear distance measurements over localized areas [11].
- **Projected Coordinate Systems (PCS)**: Minimize distortion and ensure that modeled dimensions correspond to horizontal ground distances. Examples include State Plane Coordinate Systems (SPCS) or Universal Transverse Mercator (UTM) zones [11].

**Rule**: Always configure the GIS project with an appropriate projected CRS (e.g., State Plane or UTM) before entering COGO dimensions to ensure accurate measurements [11, 21].

## Georeferencing Historical Imagery

Georeferencing aligns unreferenced raster graphics (e.g., historical plat maps, scanned surveys) with a projected coordinate reference system [11].

### Manual Georeferencing Workflow (QGIS Example) [24]

1.  **Raster Ingestion**: Load the scanned map file into the QGIS Georeferencer tool.
2.  **Coordinate System Configuration**: Set the Target Spatial Reference System (SRS) to match the original projection or the target project CRS.
3.  **Ground Control Point (GCP) Selection**: Identify static, recognizable landmarks common to both the historical scan and a reference basemap (e.g., road intersections, stone walls, river bends) [23].
4.  **Interactive Point Entry**: Add a minimum of three GCPs for a first-order affine transformation; eight to ten well-distributed points are recommended to minimize error [24].
5.  **Warping and Resampling Parameters**: Select transformation type (e.g., Polynomial 1 for scaling/rotation, Projective/Thin Plate Spline for distorted maps) and resampling method (e.g., Bilinear or Cubic) [24, 27, 29].
6.  **Execution and Overlay Verification**: Generate a georeferenced GeoTIFF and verify its alignment against modern vector layers or orthophotos [11, 25].

## Combined Scale Factor

When reconstructing boundaries from paper plats, distances are horizontal ground distances, while GIS software calculates planimetric grid distances. These systems differ by the **Combined Scale Factor (CSF)**, which accounts for site elevation and map projection distortion [18].

## References

[11] Coordinate Geometry Construction and System Configuration. *Online Land Surveying Guide*.
[18] Combined Scale Factor. *Online Land Surveying Guide*.
[21] Advanced Digitizing Panel in QGIS. *Online Land Surveying Guide*.
[23] Ground Control Point Selection. *Online Land Surveying Guide*.
[24] Manual Georeferencing Workflow. *Online Land Surveying Guide*.
[25] Overlay Verification. *Online Land Surveying Guide*.
[27] Resampling Method. *Online Land Surveying Guide*.
[29] Transformation Types. *Online Land Surveying Guide*.
