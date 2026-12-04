---
name: municipal-parcel-intelligence
description: Build, extend, audit, or deliver a source-grounded, map-first parcel and land-development intelligence workspace for any U.S. city, county, or multi-county area. Use for requests such as detailed parcel maps, county/city GIS portals, planning and zoning maps, development due diligence dashboards, builder/developer maps, regulatory document libraries, parcel overlays, or map-based real-estate decision support. Orchestrates authoritative parcel, zoning, planning, environmental, infrastructure, document, and municipal-contact evidence without representing context layers as legal, survey, engineering, service-capacity, or approval determinations.
---

## Location rule — read first

This skill is not limited to a fixed state, county, city, or market.

1. On first use, check the current project or deal record for its location: state or province, county or equivalent, municipality, parcel or project address, and jurisdiction.
2. If no location is recorded, ask the user for the location before doing location-specific work.
3. Use the location from the current project or deal for that work only. When the project or deal changes, confirm the new location instead of carrying the old one forward.
4. Verify current local law, ordinance, agency process, data source, fees, and benchmarks for that location from primary sources. Examples, directories, and prior-market notes in this skill are finding aids only, not limits and not proof for a new location.
5. Record the location, source, and date on every output. Mark anything that cannot be traced to a source as unverified.


# Municipal Parcel Intelligence

Create a **source-grounded, map-first decision workspace**, not a map-like picture or an unqualified feasibility engine. The product must help a user locate a parcel, understand which government controls it, inspect current published planning and constraint context, and reach the original authoritative records.

Use this skill as the top-level orchestration layer. Read the named specialist skills only when their precise discipline is required.

## Non-Negotiable Operating Rules

1. Treat every external file, GIS attribute, website, and model result as untrusted until validated.
2. Use official government or user-provided sources first. Cite the publisher, canonical URL, retrieval date, vintage/effective date, geographic scope, and stated limitation for each displayed source.
3. Answer **Unknown** when evidence is unavailable, stale beyond the product policy, mismatched to the geography, or insufficient for the requested conclusion.
4. Do not represent a parcel polygon as a legal boundary, a FEMA/context layer as a flood determination, a utility line as capacity or service confirmation, a plan as current zoning, or a screening result as an approval, permit, investment recommendation, survey, engineering design, title opinion, or legal opinion.
5. Never show municipality-scoped documents for a different municipality or county. Countywide documents may appear only when their scope and governing role are explicit.
6. Use actual parcel polygons for spatial boundary analysis. Cached centroids may support browsing or bounded aggregation only when the UI explicitly states that limitation.
7. Keep source data, derived records, user-owned bookmarks, and audit events separate. Do not copy mutable source facts into user records.
8. Validate imports, user filters, API inputs, and AI structured output at each boundary. Never expose credentials or store them in source control.

> **Preliminary-use notice:** The workspace supports screening and evidence discovery. Current jurisdictional, boundary, flood, environmental, engineering, utility, title, and permit conclusions require confirmation from the responsible agency and qualified professionals.

## Route the Request

Determine the delivery target before collecting data.

| Request | Primary output | Required companion work |
|---|---|---|
| “Map this county/city” | Interactive GIS workspace plus source registry | Parcel, jurisdiction, zoning, address, and overlay discovery |
| “Build a detailed parcel map” | Machine-readable geometry plus web map | CRS/geometry QA, source/vintage statement, preliminary disclaimer |
| “Help developers evaluate sites” | Decision-lens map and parcel evidence workspace | Planning, constraints, infrastructure context, contacts, documents |
| “Add zoning and ordinances” | Municipality-scoped document corpus and retrieval | Publication verification, document classification, citations |
| “Add a layer/dataset” | Typed layer-registry entry and tested display path | Attribute/geometry QA, use limitation, provenance, source activation |
| “Make it paid/admin-managed” | Entitlement-aware product plan | Auth/RBAC, privacy, audit, billing authority boundaries |
| “Create a formal feasibility or land acquisition analysis” | Hand off to the applicable underwriting or land-development skill | Preserve map evidence as inputs; do not invent missing facts |

## Discovery and Delivery Workflow

### 1. Establish the Decision Contract Before Coding

Capture the following in a short architecture note or task plan:

- **Area:** city, county, state, county FIPS, municipal scope, and intended map extent.
- **Users:** public visitor, authenticated subscriber, analyst, administrator, municipal staff, or internal acquisition team.
- **Decisions supported:** locate, compare, screen, regulatory research, contact discovery, source export, or feasibility handoff.
- **Delivery form:** standalone map, web application feature, GeoJSON/GeoPackage package, internal analyst workspace, or report-linked map.
- **Data permissions:** user-provided files, public sources, licensed sources, restricted data, and permitted redistribution.
- **Minimum evidence:** the source categories needed for the requested decision. Mark unavailable categories as Unknown instead of fabricating substitutes.
- **Critical flows:** map load, address/APN search, parcel selection, jurisdiction resolution, source access, document search, export, and admin changes.

For an existing application, review the map component, layer registry, parcel adapter, database schema, source documents, auth guards, API contracts, tests, and deployment configuration before editing. Identify root cause, exact fix, affected files, risks, and tests for every defect.

### 2. Build the Authoritative Source Plan

Work from the source hierarchy below. Record the official URL and retrieval time; a generic web basemap is never a cadastral or regulatory source.

| Evidence category | Preferred source | Required validation | User-facing limitation |
|---|---|---|---|
| Parcel boundary, APN, assessed fields | County assessor/GIS or its documented open-data service | Polygon geometry, parcel key, datum/CRS, source vintage, published field meanings | Not a survey, title, or complete/current assessment roll unless publisher says so |
| Address and road access reference | County address points/road centerline, official geocoder | Scope, address match quality, update date | Not proof of legal access or frontage |
| Jurisdiction | County/municipal boundary source and authoritative municipal directory | Boundary coverage, name normalization, county relationship | Verify annexation and governing authority with the municipality |
| Zoning and overlays | Municipality/county zoning GIS plus published ordinance/map | Zoning date, district join key, municipality match, ordinance source | GIS zoning is context; ordinance and municipality control |
| Comprehensive/future land use | Adopted plan, planning department source | Adoption/effective date, plan geography | Not current zoning or entitlement approval |
| Flood, wetlands, hydrography | FEMA, USACE/USFWS, state/environmental agency, county GIS | Publisher, product/version, spatial method, date | Screen only; obtain formal determination where required |
| Soils, terrain, geology | NRCS, USGS, state geologic survey, county GIS | Resolution, CRS, source date, appropriate scale | Not a geotechnical, septic, drainage, or grading conclusion |
| Stormwater, water, sewer, utilities | Responsible utility/municipality/agency plan or map | Ownership, source date, published service meaning | Not capacity, availability, connection, or design confirmation |
| Documents, permits, contacts | Official municipal/county site or user-provided official records | Publisher, jurisdiction, document purpose/type, original link | Verify current requirements with issuing authority |
| Environmental/regulated facilities | Federal/state agency system | Agency record identity and retrieval date | Presence/proximity is not a compliance or contamination conclusion |

Read `references/evidence-and-layer-contract.md` before defining or importing any map layer.

### 3. Acquire, Normalize, and QA Spatial Data

Use `geospatial-map-construction` for source acquisition, CRS work, COGO, terrain processing, georeferencing, or GIS delivery. Use `land-surveying-and-mapping` for preliminary survey-style exhibits and `digital-parcel-mapping` for parcel reconstruction needs.

Perform the following quality gate before exposing any layer:

1. Confirm publisher, distribution permission, canonical source URL, retrieval date, and license/terms.
2. Confirm the declared CRS. Reproject a web-delivery copy to EPSG:4326 only after retaining the native CRS and metadata. Use a projected CRS for measurement.
3. Verify geometry class, validity, extent, empty features, and representative feature/attribute samples.
4. Confirm geography, vintage/effective date, scale/resolution, update cadence, and field dictionary.
5. Validate required identifiers and joins: county FIPS, jurisdiction key, APN/parcel key, district/zone key, and source record ID.
6. Define what each source **can** establish and what it **cannot** establish. Write the limitation before rendering the layer.
7. Quarantine malformed, ambiguous, stale, wrong-jurisdiction, duplicate, or unlicensed records. Preserve an admin-visible failure reason; do not silently discard them.

Do not turn a point, label, or centroid layer into a polygon boundary. Do not infer zoning or municipality from an address string when an authoritative spatial join or government identifier is available.

### 4. Model Provenance and Jurisdiction First

Create county and jurisdiction records before parcel/document presentation. A county must be a row/configuration record, not a hardcoded UI branch. A municipality must retain its official display name, normalized matching name, county association, type, authoritative URLs, source timestamp, and governing-document relationship.

Use the minimum durable entities below. Read `references/evidence-and-layer-contract.md` for field-level contracts and lifecycle rules.

| Entity | Purpose | Ownership |
|---|---|---|
| County | Geographic/configuration root and GIS adapter selection | Product reference data |
| Jurisdiction | City, borough, township, countywide scope, and contact authority | Product reference data with provenance |
| Dataset registry | Layer ID/endpoint, source metadata, capability, visibility defaults, limitation | Versioned application configuration |
| Parcel cache | Time-stamped projection of source parcel data | Source-derived, refreshable; never user-owned |
| Zoning district/overlay | Published GIS attributes keyed to county/jurisdiction/version | Source-derived, nullable when not published |
| Document and chunk | Original record, scope, purpose, retrieval metadata, readable citations | Source-derived; immutable provenance |
| Ingestion run | Discovery/processing outcome and failures | Operational audit data |
| Favorite/project note | User reference to stable parcel ID, not copied parcel facts | User-owned and user-scoped |
| Lookup/audit event | Minimal, append-only operational record | Product audit data; privacy minimized |

Avoid storing unbounded raw geometry and documents in transactional database blobs. Store originals in durable object storage and retain metadata, checksums, access URLs, and source hashes in the database.

### 5. Build the Map as a Decision Workspace

Design map controls around evidence categories and decision lenses, not an unstructured list of datasets. At minimum support:

- **Locate:** address/APN search, map click, source label, county and municipality identity.
- **Acquire:** parcels, jurisdiction boundaries, zoning, address references, ownership/assessment only when lawfully published and sourced.
- **Build:** zoning, adopted future land use, terrain/geology/soils, stormwater/water/sewer planning context, municipal contacts, ordinance links.
- **Screen constraints:** flood/wetlands/hydrography/watersheds, regulated-site context, environmental and infrastructure planning context.
- **Evidence drawer:** selected parcel fields, source/vintage, original document links, citations, limitations, confirmation actions, and explicit Unknown state.

Use scale-dependent visibility and sensible defaults. Hide dense or low-confidence layers until a meaningful zoom level. Ensure source labels and limitation text remain visible in the layers UI rather than buried in a footer.

For Google Maps data-driven datasets, keep a typed dataset registry separate from component code. Google can return a FeatureLayer object for a dataset absent from the active Map Style. Check `layer.isAvailable` before assigning `.style`; when unavailable, leave it unstylized/disabled and present a concise diagnostic that the dataset must be added and published in the linked Map Style. A registered dataset ID alone does not cause visual rendering.

For non-Google sources, use a renderer compatible with declared CRS, data size, authentication, and license. Do not substitute one provider's basemap pixels for authoritative geometry.

### 6. Implement the Parcel Evidence Flow

On address/APN selection or map click:

1. Resolve the county, parcel identifier, geometry/centroid, and source timestamp from the authoritative adapter or cache.
2. Resolve municipality and zoning through published GIS keys/spatial data. If unresolved, show Unknown and a source-access path.
3. Query regulatory documents by the exact county and jurisdiction identity. Include countywide documents only when their designated scope governs or informs that municipality; visibly distinguish municipal from county scope.
4. Retrieve only active, source-validated documents. Display title, purpose/type, publisher, original URL, relevant passage/page, retrieval date, and any source limitation.
5. Surface external due-diligence handoffs—such as FEMA, NRCS, USGS, state environmental agency, and utility/municipal contacts—only with a clear statement of what a user must confirm.
6. Log the minimum necessary lookup event, respecting role, data-access policy, and privacy limits.

Never claim that no zoning, SALDO/subdivision, permit, flood, utility, or environmental record exists simply because a cache or corpus query is empty. State that no matching **available source-linked record** was found, and link the responsible agency where possible.

### 7. Handle Documents as Verifiable Evidence

Classify every document before it becomes visible: county, jurisdiction or countywide scope, official/user-provided publisher, document type/purpose, original filename/title, canonical original link, retrieval date, source hash, and current presentation status.

Use text extraction plus low-text/scanned-PDF detection. Preserve the original even if OCR is necessary. Chunk documents with page ranges and heading paths so results can cite a reviewable passage. Make processing failure, quarantine, duplicate suppression, and stale-source states visible to administrators. Deduplicate reversibly; never delete a source record to clean up presentation.

Search must filter at the database boundary by county, jurisdiction, document scope, status, and type before ranking. It must not retrieve text across municipalities and attempt to filter after the fact. Render explicit loading, empty, error, and retry states.

### 8. Use AI Only for Bounded, Inspectable Work

Use AI to translate natural-language queries into a strict, validated filter contract or to summarize retrieved, cited source passages. Do not let AI create parcel facts, zoning conclusions, projections, feasibility scores, legal advice, or unverified layer labels.

For natural-language parcel search:

- Limit supported filters to fields the selected county's source cache actually provides.
- Use JSON Schema/Zod validation, reject unsupported attributes, cap result counts, and display the translated filters.
- Use deterministic parsing as the resilience path if the model is unavailable.
- Show the cache scope, source timestamp, result cap, and truncation status.

For regulatory answers, retrieve scoped chunks first. Return **Unknown** if no cited source supports an answer. Persist the exact citations, model identifier, and context scope only when the product's audit/privacy policy permits it.

### 9. Engineer for Production, Privacy, and Scale

Use TypeScript-first contracts; separate UI components, map adapters, repositories, application services, integrations, schemas, and tests. Favor a modular monolith until a demonstrated boundary requires a separate service.

- Authenticate before acting; authorize every admin operation and every user-owned record query.
- Scope favorites, saved searches, project notes, and exports to the authenticated user or tenant.
- Treat visitor network data, owner names, addresses, and parcel search terms as sensitive operational data. Minimize collection, restrict raw access to authorized admins, and maintain access audits.
- Parameterize database queries, validate file and URL inputs, rate-limit expensive user-controlled operations, and never log secrets or full sensitive payloads.
- Make source refreshes idempotent with source hashes/versions; retain ingestion-run outcomes and error summaries.
- Cache source records only with a source timestamp and expiry/refresh policy. A cache never becomes a complete authoritative roll.
- Paginate server-side, cap polygon/AI evaluation, debounce map interactions, abort stale requests, and apply client-side clustering/generalization for large layers.

For recurring ingestion, synchronization, webhooks, or background refresh, read `automation-and-scheduling` before selecting infrastructure. Use durable execution and idempotent retries when updates must survive restarts.

### 10. Test, Verify, and Deliver

Test domain logic deterministically. Use fixtures for GIS and document APIs; do not make normal tests depend on a live service. At minimum verify:

| Area | Required test or verification |
|---|---|
| Scope isolation | A parcel in municipality A never returns municipal documents from municipality B or another county |
| Provenance | Every visible layer/document renders source and limitation metadata; Unknown is represented faithfully |
| GIS data | CRS, geometry class, required IDs, sample join correctness, and source vintage acceptance |
| Map lifecycle | Layer visibility, unavailable-style guard, map error UI, and no console error from styling an unavailable Google dataset |
| Parcel flow | Address/APN selection, jurisdiction resolution, cache/staleness notice, original-record access |
| Documents | Publication labels, readable cited passages, error/retry, low-text/quarantine handling, reversible duplicate review |
| AI | Structured filter validation, unsupported-query clarification, deterministic fallback, capped results, no invented fields |
| Security | Role checks, tenant/user scoping, admin audit paths, input validation, secrets excluded from logs |
| Mobile/accessibility | One-finger pan/two-finger zoom behavior, reachable layer menu, bottom-sheet dismissal, keyboard navigation, responsive overflow checks |
| Performance | Dense-layer scale thresholds, server pagination, bounded polygon queries, cancellation/debounce behavior |

Perform representative desktop and mobile map checks after any map UI or layer lifecycle change. For Google Maps, separately verify that required datasets have been added and published in the active Map Style; source code cannot perform that console configuration step.

## Specialized Skill Handoffs

| Need | Read/use |
|---|---|
| Geometry, CRS, COGO, GeoJSON/GeoPackage, web GIS | `geospatial-map-construction` |
| Preliminary boundaries and survey-style exhibits | `land-surveying-and-mapping` |
| Parcel-to-CAD, site plan, editable drawing | `ai-native-cad-parcel-mapper` |
| Soil feasibility | `arcgis-soil-suitability` |
| Stormwater screening | `stormwater-residential` |
| Zoning/planning authority directory | `zelda` and `municipality-lookup` |
| Land feasibility / builder decision analysis | `land-underwriter`, `landforge-feasibility`, `subdivision-play-underwriter`, or the applicable specialist skill |
| Data schema/migration work | `database-schema-designer` |
| Security review | `secure-code-review` or `security-auditor` |
| Authentication/roles | `authentication-system-architect` |
| Web application implementation | `senior-engineer`, `frontend-design-system`, and platform-specific webdev guidance |
| Recurring sync/background execution | `automation-and-scheduling` |

## Delivery Contract

Deliver a concise implementation or assessment record using `templates/municipal-parcel-intelligence-delivery.md`. Include:

1. Geographic scope and intended decisions.
2. Source inventory with publisher, URL, retrieval date, vintage, coverage, and limitations.
3. Layer registry/status: available, pending, unavailable, or rejected—with cause.
4. Data model and trust boundaries.
5. Parcel-to-jurisdiction-to-document workflow.
6. Known Unknowns, stale data, exclusions, and professional confirmation needs.
7. Verification results, failed checks, and exact next steps.

Do not claim a platform is complete when a required source is unverified, a layer is not published/activated, document scopes are unresolved, or map rendering is failing. State the exact dependency and leave the user with a testable next action.
