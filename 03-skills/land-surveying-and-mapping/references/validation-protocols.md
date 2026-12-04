# Validation Protocols for Preliminary Surveys

This document outlines the essential validation protocols for ensuring the geometric integrity and accuracy of preliminary survey outputs. These checks are critical before generating final exhibits.

## Traverse Closure and Misclosure Checks

A closed traverse boundary should mathematically end at its starting coordinate. Discrepancies, known as misclosure, arise from measurement inaccuracies or historical errors [18].

### Calculation of Misclosure

For each boundary leg with distance `D` and azimuth `α` [49]:

- **Change in Northing (Latitude)**: `ΔN = D * cos(α)`
- **Change in Easting (Departure)**: `ΔE = D * sin(α)`

For a closed loop traverse of `n` courses, the theoretical sum of all latitudes and departures must be zero [47]. Actual sums yield misclosure errors in Northing (`C_L`) and Easting (`C_D`) axes [49].

- **Total Linear Misclosure Distance (`E`)**: `E = sqrt(C_L^2 + C_D^2)` [49]
- **Precision Ratio**: `Precision = Perimeter / E` [48]

### Allowable Limits

Standard surveying practice requires precision ratios of `1:5,000` to `1:10,000` depending on regional regulatory standards [48].

### Adjustment Methods

If misclosure is within allowable limits, it is distributed using adjustment methods [19]:

| Adjustment Method | Primary Mathematical Assumptions | Ideal Use Case |
| :---------------- | :------------------------------- | :------------- |
| **Compass (Bowditch) Rule** | Error proportional to course length; equal precision in angular and linear measurements [46, 49, 50, 52]. | General boundary traverses and legal parcel construction. |
| **Transit Rule** | Angular measurements more precise than linear; error distributed based on magnitude of individual coordinate changes [46, 49, 52]. | Theodolite/EDM traverses with high angular precision. |
| **Crandall Method** | Angular directions completely precise; error distributed strictly to linear distances via least-squares [46]. | Preservation of precise curves and tangent segments. |

## Self-Validation Protocol (Agent Smith Survey Skill) [Page 11, Agent_Smith_Survey_Skill.pdf]

Before generating the final PDF, an internal diagnostic must be run against the drafted geometry:

-   **Closure Check**: Does the geometric boundary physically close back to the origin point?
-   **Inverse Variance**: The difference between inversed coordinate distances and annotated distances must NOT exceed `<0.01 feet`.
-   **Bearing Variance**: The difference between inversed bearings and annotated bearings must NOT exceed `<0.01 seconds`.

## References

[18] Traverse Misclosure. *Online Land Surveying Guide*.
[19] Adjustment Methods. *Online Land Surveying Guide*.
[46] Adjustment Method Details. *Online Land Surveying Guide*.
[47] Theoretical Sums. *Online Land Surveying Guide*.
[48] Precision Ratio. *Online Land Surveying Guide*.
[49] Calculation of Misclosure. *Online Land Surveying Guide*.
[50] Bowditch Rule. *Online Land Surveying Guide*.
[52] Transit Rule. *Online Land Surveying Guide*.
