# Subdivision Yield Analysis and Design Constraints

This document outlines the principles and algorithms for maximizing lot yield in subdivision design, incorporating constraints such as minimum area, frontage, and setbacks.

## Slide Line Logic for Subdivision Routing

-   **Algorithm**: Apply parcel creation algorithms to the parent polygon based on underwriting requests for yield analysis. This involves partitioning a larger parcel into smaller, developable lots.
-   **Minimum Area**: Each resulting lot must meet a minimum area requirement (e.g., 450 sq m).
-   **Minimum Frontage**: Each lot must have a minimum frontage offset (e.g., 30 m) along a public right-of-way.
-   **Geometric Gaps**: Distribute any remainder area to ensure zero geometric gaps between lots.

## Setbacks and Buildable Area

-   **Front, Side, Rear Setbacks**: Adhere to local zoning ordinances for setbacks, which define the minimum distance a building must be from property lines.
-   **Buildable Envelope**: The area within a lot where structures can be legally built, considering setbacks, easements, and other restrictions.
-   **Usable Area**: The portion of the gross acreage that is developable after accounting for environmental constraints (e.g., wetlands, floodplains), infrastructure (e.g., roads, utilities), and undevelopable areas.

## Lot Yield Estimation

Lot yield is the number of developable lots that can be created from a given parcel of land. It is influenced by:

-   **Gross Acreage**: Total land area.
-   **Net Developable Acreage**: Gross acreage minus undevelopable areas.
-   **Zoning Density**: Minimum lot size, maximum density, and other zoning requirements.
-   **Infrastructure Constraints**: Availability and cost of extending utilities and roads.
