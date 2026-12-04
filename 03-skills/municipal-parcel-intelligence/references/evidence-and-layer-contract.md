# Evidence and Layer Contract

Use this reference while designing a dataset registry, import adapter, parcel record, document corpus, or map UI. Keep immutable/source metadata separate from application-derived behavior.

## 1. Dataset Registry Contract

Treat the registry as a typed, version-controlled source of truth. It describes a layer; it does not prove the layer is visually active in a third-party map console.

```ts
export type DecisionLens = "locate" | "acquire" | "build" | "constraints";
export type LayerAvailability = "available" | "pending_activation" | "unavailable" | "rejected";

export interface DatasetDefinition {
  key: string;                       // Stable application identifier; not a display label
  label: string;
  category: "parcel" | "jurisdiction" | "zoning" | "planning" | "physical" | "environmental" | "infrastructure" | "facility" | "address";
  provider: "google_dataset" | "arcgis_feature_service" | "wms" | "vector_tile" | "geojson" | "other";
  providerIdOrUrl: string;
  sourceLabel: string;
  sourceUrl: string;
  publisher: string;
  retrievedAt: string;               // ISO 8601
  vintage: string | null;            // Do not invent when source omits it
  coverage: string;                  // e.g., county/state/municipality
  declaredCrs: string | null;
  geometryType: "point" | "line" | "polygon" | "raster" | "table" | "unknown";
  defaultVisible: boolean;
  minZoom: number | null;
  decisionLenses: readonly DecisionLens[];
  purpose: string;                   // Positive decision context
  limitation: string;                // Explicit non-determination boundary
  availability: LayerAvailability;
  availabilityDetail: string | null; // e.g. Map Style activation requirement
}
```

Validate the definition at application start or CI time. Reject blank publisher/source URLs for public content, an unsupported provider, a geometry type inconsistent with the renderer, duplicate `key`, or a `defaultVisible` dense layer without a scale threshold unless the map is intentionally small.

## 2. Source Status Vocabulary

Use one consistent state model throughout the UI and admin experience.

| State | Meaning | User-facing behavior |
|---|---|---|
| Available | Source passed QA and can be rendered/retrieved | Display source, vintage, purpose, limitation, and control |
| Pending activation | Valid source is registered but a provider console/configuration step is incomplete | Disable or explain control; include exact owner action |
| Processing | Intake/run is active; content is not yet a visible source | Do not use for regulatory claims |
| Quarantined | File/layer failed validation or scope verification | Admin-only reason and remediation path |
| Stale | Source exceeds product freshness policy or source says it is superseded | Display with staleness warning or hide by policy |
| Unknown | No source or insufficient source evidence exists | Say Unknown, link responsible agency when available |
| Rejected | Source is incompatible, unlicensed, malformed, or outside requested geography | Record cause and do not expose it |

Do not replace any state with a false negative such as “no zoning” or “no wetlands.” The state describes product evidence availability, not the real-world condition.

## 3. Parcel and Jurisdiction Resolution Contract

Resolve records in this order:

1. Identify county via authoritative source configuration or reliable source record.
2. Identify the source parcel key/APN and store its published display form separately.
3. Resolve the governing jurisdiction using the authoritative parcel attribute or a verified spatial join against municipal polygons. Preserve which method produced the match.
4. Resolve zoning through a published join key/attribute or controlled spatial relationship. Preserve the zoning source timestamp and ordinance/mapping caveat.
5. Match document evidence only on exact county and jurisdiction IDs. Include countywide documents only if they are explicitly marked county scope and legitimately relevant.
6. When multiple sources conflict, display source provenance and current status; do not merge values by assumption.

A search result without an authoritative municipality match must not receive municipality-specific regulatory documents. Use **Unknown — municipality not resolved from available source data** and direct the user to the appropriate planning office.

## 4. Document Evidence Contract

Each visible document needs these minimum fields:

| Field | Requirement |
|---|---|
| Stable record ID | Durable database/source identifier |
| County and scope | County FIPS plus `municipal` or `county` scope |
| Jurisdiction ID | Required for municipal documents; null only for countywide source documents |
| Publisher/source kind | Official web, government repository, user-provided official record, or approved legacy source |
| Title and original filename | Preserve published title and raw filename for audit |
| Purpose/type | Zoning, SALDO/subdivision, stormwater, sewer/water, plan, fee, permit, building code, floodplain, or other |
| Original URL/storage link | Durable source access path; never a fabricated link |
| Retrieval/source review timestamp | Enables staleness review |
| Hashes | Source-byte hash and extracted-text hash when applicable |
| Processing status | Visible only if source passed publication/scope validation |
| Citation locations | Page/range and heading path for retrieved content |

Classify a document only when the municipality/county and purpose are supported by the source. An ambiguous filename goes to review instead of the public corpus. Duplicate suppression is a presentation action—not deletion—and must retain the original source and the administrator’s reason.

## 5. Context-Layer Wording Library

Use specific language that describes the data correctly.

| Category | Preferred wording | Do not say |
|---|---|---|
| Parcel geometry | “Published parcel-reference context; not a legal survey.” | “Legal property lines” |
| Zoning GIS | “Published zoning-district context; confirm ordinance and municipal interpretation.” | “Approved zoning rights” |
| Future land use | “Adopted/planning future land-use context; not current zoning.” | “Zoning” |
| FEMA/hydrology | “Flood/hydrology screening context; obtain the applicable official determination.” | “This parcel is/is not in flood zone” unless exact formal product and method support it |
| Wetlands | “Environmental screening context; not a jurisdictional wetland determination.” | “Wetlands on the property” based only on a broad overlay |
| Soils/geology | “Physical-site context; not a geotechnical, septic, or construction recommendation.” | “Buildable soils” |
| Water/sewer | “Published infrastructure/planning context; not capacity, availability, or connection confirmation.” | “Utilities are available” |
| Stormwater | “Stormwater planning/context layer; not an approved drainage design.” | “Stormwater requirements are satisfied” |
| Facility/tank | “Location context; verify current operating, registration, and environmental status.” | “Environmental issue” |
| Centroid aggregation | “Cached source-record centroids; not parcel-boundary intersection.” | “All parcels inside the drawing” |

## 6. Google Maps Dataset Activation Gate

A Google Maps Dataset ID and a browser FeatureLayer object do not prove a layer is ready. To activate an intended overlay:

1. Add the dataset to the Cloud Map Style linked to the configured **vector Map ID**.
2. Configure data-driven styling in that Map Style when required.
3. Publish the style.
4. Load the production/preview map, enable the layer, and inspect fresh browser console output.
5. Keep the application guard: assign `.style` only when `FeatureLayer.isAvailable === true`.
6. Record `pending_activation` if the app can register the source but the provider console has not published it.

Do not “fix” an unavailable Google layer by suppressing an error and labeling it active. The safe state is unavailable/pending activation with a precise administrator action.

## 7. Evidence Freshness Policy

Set a product-specific freshness threshold by category. Retain the publisher’s own vintage/effective date even if retrieval was recent. Examples of questions to answer per source:

- Was the source superseded or withdrawn?
- Is the publication date or effective date known?
- Is the source complete for the requested geography?
- Does the source publish a change date or refresh cadence?
- Does the task require current legal/permit status that a static map cannot establish?

If the answer is not supported, show the record as available-with-limitations or Unknown; do not manufacture a current status.
