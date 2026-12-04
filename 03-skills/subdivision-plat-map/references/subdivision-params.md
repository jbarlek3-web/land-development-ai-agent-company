# Subdivision Parameters

The automated subdivision logic requires specific parameters to determine how the parent parcel is split into individual lots. These parameters align with typical municipal zoning requirements.

## Parameter Schema

| Parameter | Type | Default (US) | Description |
| :--- | :--- | :--- | :--- |
| `min_lot_area_sqft` | Float | 5,000 | The absolute minimum area required for a single lot. |
| `min_frontage_ft` | Float | 50.0 | The minimum distance a lot must border the designated road edge. |
| `min_depth_ft` | Float | 100.0 | The minimum perpendicular distance from the road edge to the rear lot line. |
| `frontage_offset_ft` | Float | 5.0 | Optional setback distance from the actual road edge for drawing the front lot line. |
| `remainder_rule` | String | `last_lot` | Determines how leftover land is handled. Options: `last_lot` (add all remainder to the final lot), `distribute` (divide remainder equally among all lots), or `dedicate` (leave as common area/open space). |
| `road_edge_index` | Integer | `0` | The index of the boundary segment that serves as the road frontage. |
| `require_frontage` | Boolean | `True` | If True, every lot must have frontage on an existing or new road. |
| `auto_add_roads` | Boolean | `False` | If True, the engine will automatically design and add roads if frontage is insufficient. |

## Implementation Notes

When executing the subdivision logic, the engine should:
1. Identify the road frontage edge.
2. Calculate the maximum number of lots possible based on `Total_Area / min_lot_area_sqft` and `Total_Frontage / min_frontage_ft`.
3. Use the more restrictive of the two constraints to determine the actual lot count.
4. Slice the polygon perpendicular to the road edge at intervals of `Total_Frontage / Lot_Count`.
5. Apply the `remainder_rule` if the geometry results in a final lot that violates the minimums.
