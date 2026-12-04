---
name: autonomous-parcel-sourcing
description: "Find land parcels that fit company-supplied criteria for the current project location, using authorized public GIS, flood, topography, access, and zoning sources. Adapted from a stored parcel-sourcing skill with fixed model criteria removed."
---

# Autonomous Parcel Sourcing

## Location rule — read first

This skill is not limited to a fixed state, county, city, or market. On first use, check the current project or deal record for its location. If no location is recorded, ask the user for the location before doing location-specific work. Use that location for the current project or deal only, verify current local law, agency process, data sources, and benchmarks from primary sources, and record location, source, and date on every output.

## Inputs needed before starting

- Project or deal location, confirmed under the location rule above.
- Company buy criteria supplied by the Human Owner: acreage range, product type, zoning or land-use categories, access, utilities, constraints, price basis, and exclusions. This skill provides no fixed criteria.
- Approved data sources and access method for that location.

## Workflow

1. Confirm the search area from the current project or deal record, or ask the user.
2. Find the official parcel, zoning, flood, soils, topography, and utility sources for that jurisdiction. Use only authorized access.
3. Screen parcels against the supplied buy criteria. Record parcel identifier, owner of record as shown by the source, acreage basis, zoning indication, access, flood and environmental flags, and source date.
4. Separate facts from indications. GIS acreage, zoning, and ownership displays are indications until verified against the controlling record.
5. Rank candidates only by the supplied criteria. Mark unverified fields as unverified.
6. Hand the ranked list to the Land Acquisition Manager or Human Owner. Do not contact owners or brokers from this skill.

## Outputs

- Ranked candidate list with location, parcel identifier, criteria fit, flags, sources, and dates.
- Excluded-parcel list with the reason for exclusion.
- Source register for the jurisdiction so the next project in a new location starts by verifying its own sources.

## Human approval

Human Owner approval is required before outreach, spending on data or reports, or any offer. This skill sends nothing and commits the company to nothing.
