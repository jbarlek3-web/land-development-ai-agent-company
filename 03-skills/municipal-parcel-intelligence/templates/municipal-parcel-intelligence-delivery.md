# [Area] Municipal Parcel Intelligence Delivery Record

## Scope and intended use

This workspace covers **[city/county/state]** for **[user roles and decision types]**. It is designed for source discovery and preliminary screening. It is not a legal boundary survey, title opinion, flood determination, utility-capacity confirmation, engineering design, permit decision, or investment recommendation.

## Geographic identity

| Item | Value | Source |
|---|---|---|
| State | [State] | [Source] |
| County / FIPS | [County / FIPS] | [Source] |
| Municipality scope | [Municipalities or city limits] | [Source] |
| Primary map CRS | [EPSG / provider CRS] | [Source] |
| Retrieval date | [ISO date] | Internal run metadata |

## Source and layer inventory

| Layer / evidence | Publisher and canonical source | Vintage / retrieval | Coverage | Decision context | Limitation | Status |
|---|---|---|---|---|---|---|
| [Parcels] | [Publisher + URL] | [Date] | [Area] | [Purpose] | [Limitation] | [Available / Pending / Unknown] |
| [Zoning] | [Publisher + URL] | [Date] | [Area] | [Purpose] | [Limitation] | [Status] |
| [Future land use] | [Publisher + URL] | [Date] | [Area] | [Purpose] | [Limitation] | [Status] |
| [Flood / wetlands / soils / infrastructure] | [Publisher + URL] | [Date] | [Area] | [Purpose] | [Limitation] | [Status] |

## Parcel evidence flow

1. **Locate:** [Address/APN/map-click flow and authoritative source].
2. **Resolve jurisdiction:** [Method and source].
3. **Resolve zoning/context:** [Published GIS field/join and limitation].
4. **Retrieve documents:** [Exact county + jurisdiction scope logic, including countywide condition].
5. **Confirm externally:** [Agency links or contacts for current determinations].

## Data model and trust boundaries

| Domain | Authoritative owner | Stored data | Access rule |
|---|---|---|---|
| Parcel source records | [County/agency] | [Cache/projection fields and timestamps] | [Scope] |
| Documents | [Publisher] | [Metadata, source link, citations, object storage pointer] | [Scope] |
| User data | [User/tenant] | [Favorites, saved views, notes] | [User/tenant isolation] |
| Admin operations | [Product] | [Ingestion runs, review/audit events] | [Admin-only] |

## Known Unknowns and confirmation actions

| Topic | Current evidence state | What cannot be concluded | Responsible confirmation source |
|---|---|---|---|
| [Example: utility capacity] | [Unknown / context only] | [No capacity determination] | [Utility / municipality] |
| [Example: wetlands] | [Screening context] | [No jurisdictional determination] | [Agency / qualified professional] |

## Verification

| Check | Result | Evidence / test |
|---|---|---|
| Spatial QA and CRS | [Pass/Fail] | [Command/test/report] |
| County/municipality document isolation | [Pass/Fail] | [Test] |
| Layer provenance and limitations | [Pass/Fail] | [Test/UI review] |
| Map availability / provider activation | [Pass/Fail/Pending] | [Console/UI verification] |
| Mobile and accessibility checks | [Pass/Fail] | [Viewport/device check] |
| Type-check and test suite | [Pass/Fail] | [Command/results] |

## Next actions

1. [Concrete action, owner, dependency]
2. [Concrete action, owner, dependency]
3. [Concrete action, owner, dependency]
