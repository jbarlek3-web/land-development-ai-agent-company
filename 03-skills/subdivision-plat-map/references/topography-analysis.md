# Topography Analysis for Subdivisions

This reference guides the analysis of topographic data (elevation, slope, and contours) to ensure that road layouts and lot yields are feasible and environmentally sound.

## Data Sources

1. **Maryland iMap Elevation Services:** Provides DEM, Hillshade, Slope, and Contours [1].
2. **USGS National Map:** Source for 1/3 arc-second DEM data.
3. **LiDAR Data:** High-resolution elevation data (typically 1-2ft contours) available for most Maryland counties.

## Analysis Workflow

### 1. Slope Calculation
- **Constraint:** Road grades should be <10%.
- **Constraint:** Building sites should avoid slopes >25%.
- **Logic:** Calculate the slope across the parcel. Identify "no-build" zones where slopes are excessive.

### 2. Drainage & Hydrology
- **Logic:** Identify natural drainage paths and low points.
- **Logic:** Roads should avoid crossing major drainage swales or creating "dams" that block natural water flow.
- **Buffer:** Maintain a 100ft buffer from streams or wetlands (per Maryland Critical Area or local environmental regulations).

### 3. Road Alignment
- **Logic:** Align roads along ridge lines or parallel to contours to minimize "cut and fill" earthwork.
- **Logic:** Cross contours at an angle to maintain a steady grade rather than going straight up a steep hill.

## Feasibility Flags

| Flag | Trigger | Impact |
| :--- | :--- | :--- |
| **Steep Slope** | >15% grade on road path | May require significant earthwork or retaining walls. |
| **Wetland Potential** | Low points/Hydric soils | May limit lot yield or require environmental permitting. |
| **High Relief** | >50ft elevation change | Increases infrastructure costs and complexity. |

---

### References
[1] [Maryland iMap Elevation Services](https://data.imap.maryland.gov/search?layout=grid&tags=elevation)
