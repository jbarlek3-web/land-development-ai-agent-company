# Annotation Standards

All generated plat maps must adhere to the following annotation and labeling standards.

## 1. Bearing Notation (Whole Circle Bearing)
- Bearings must be displayed in the standard surveyor format: Quadrant, Degrees, Minutes, Seconds (optional), Direction.
- **Format:** `N 45° 30' 15" E` or `S 12° 00' W`.
- **Calculation:** Bearings are calculated based on the angle of the line segment relative to True North (or Grid North, depending on the projection).
- **Rounding:** Round to the nearest minute if seconds are not required by the user.

## 2. Distance Notation
- Distances must be displayed alongside the bearing for every exterior and interior lot segment.
- **Format:** `125.50'` or `125.50 ft`.
- **Rounding:** Round to two decimal places.

## 3. Lot Labeling
- Each subdivided lot must have a central label.
- **Format:**
  ```
  Lot 1
  5,250 sq ft
  0.12 Acres
  ```
- The label should be placed at the geometric centroid of the lot polygon. If the centroid falls outside the polygon (e.g., in a crescent-shaped lot), use a point guaranteed to be inside the polygon (e.g., `polygon.representative_point()`).

## 4. Title Block
The plat map must include a title block in one of the corners (typically bottom right). The title block must contain:
- **Project/Parcel Name:** (e.g., "Smith Tract Subdivision")
- **Parcel ID / APN:**
- **Date:** Current date of generation.
- **Total Area:** (e.g., "Total Area: 2.50 Acres")
- **Lot Count:** (e.g., "Total Lots: 10")
- **Scale:** (e.g., "1 inch = 50 feet" or a visual scale bar)

## 5. Mandatory Disclaimer
The following text must appear prominently at the bottom of the map, outside the title block:
**"FOR EVALUATION PURPOSES ONLY — NOT A LICENSED SURVEY"**
