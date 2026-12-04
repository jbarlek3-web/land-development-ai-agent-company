# Cadastral Standards and Historical Unit Conversion

This document outlines the key cadastral standards, historical unit conversions, and angular translation methods required for accurate parcel reconstruction.

## Public Land Survey System (PLSS) vs. Metes and Bounds

- **PLSS**: Used in 30 public land states. Data available from BLM General Land Office (GLO) Records database [3].
- **Metes and Bounds**: Used in the original 13 colonies and several other states. Records found in state and county repositories [5]. Property descriptions rely on directions, distances, natural features, and adjoiner calls [7].

## Historical Unit Conversion

Accurate conversion of archaic linear units to modern standards is crucial. The standard foot and US survey foot differ by approximately two parts per million [17].

| Historical Unit | Abbreviation / Synonym | Equivalent in U.S. Survey Feet | Equivalent in Meters |
| :-------------- | :--------------------- | :----------------------------- | :------------------- |
| **Standard Foot** | ft | 0.999998 | 0.304799 |
| **U.S. Survey Foot** | US ft | 1.000000 | 0.304800 |
| **Link** | lk | 0.66 | 0.201168 |
| **Rod / Pole / Perch** | rd / pl / pch | 16.5 | 5.0292 |
| **Chain** | ch | 66 | 20.1168 |
| **Texas Vara** | vr | 33.3333 (33 1/3 inches) | 0.846666 |
| **Mile** | mi | 5280 | 1609.344 |

## Angular Translation: Quadrant Bearings to Azimuth

Historical quadrant bearings (e.g., N 45° 30' E) must be translated into modern azimuth format for computational data entry in GIS and CAD systems [17].

- Quadrant 1 (NE): Azimuth = Bearing
- Quadrant 2 (SE): Azimuth = 180° - Bearing
- Quadrant 3 (SW): Azimuth = 180° + Bearing
- Quadrant 4 (NW): Azimuth = 360° - Bearing

## References

[3] BLM General Land Office Records. *Bureau of Land Management*.
[5] State and County Repositories. *Online Land Surveying Guide*.
[7] Metes and Bounds System. *Online Land Surveying Guide*.
[17] Historical Unit Conversion. *Online Land Surveying Guide*.
