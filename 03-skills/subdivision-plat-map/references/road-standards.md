# Road Development Standards

This reference defines the standards for incorporating new roads into subdivision plat maps when the parent parcel lacks sufficient road frontage for all proposed lots.

## Road Design Parameters

When adding roads to a subdivision, use the following default parameters (based on typical standards for rural/suburban residential subdivisions):

| Parameter | Default Value | Description |
| :--- | :--- | :--- |
| `road_right_of_way_ft` | 50.0 | The total width of the dedicated road right-of-way. |
| `road_pavement_width_ft` | 24.0 | The width of the actual paved surface (typically centered in the ROW). |
| `cul_de_sac_radius_ft` | 50.0 | The radius of the circular turnaround at the end of a dead-end road. |
| `min_road_frontage_ft` | 50.0 | The minimum lot frontage required on the new road. |
| `max_cul_de_sac_length_ft`| 1,000 | The maximum length allowed for a dead-end road. |

## Road Layout Logic

When a parcel is subdivided and some lots do not have direct frontage on an existing public road, the following logic must be applied:

1. **Access Requirement:** Every lot MUST have direct frontage on a public road or an approved private road/easement.
2. **Road Placement:**
   - Roads should follow the natural topography to minimize grading and environmental impact.
   - For deep parcels, a central road (spine) is typically used to provide access to interior lots on both sides.
   - For wide parcels, multiple entry points or a loop road may be more appropriate.
3. **Frontage Calculation:**
   - Frontage is measured along the road right-of-way line.
   - On cul-de-sacs, frontage is measured along the arc of the turnaround.
4. **Topographic Consideration:**
   - Roads should not exceed a 10% grade (10 ft rise per 100 ft horizontal).
   - Avoid crossing wetlands or steep slopes (>15%) whenever possible.

## Reference Sources

- Caroline County Road Design Manual [1]
- Caroline County Subdivision Ordinance, Chapter 162 [2]

---

### References
[1] [Caroline County Road Design Manual](https://www.carolinemd.org/DocumentCenter/View/3046)
[2] [Caroline County Code Chapter 162: Subdivision of Land](https://ecode360.com/8726072)
