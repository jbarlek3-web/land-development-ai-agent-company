# County GIS Registry

Verified public ArcGIS FeatureServer endpoints — no token required.
Add new counties here after confirming access with `detect_fields.py`.

## How to Find a County's Endpoint

1. Search `{County} {State} GIS open data` — look for ArcGIS Hub pages (`hub.arcgis.com` or `data-{county}.opendata.arcgis.com`)
2. Find the Tax Parcels or Parcel dataset → click "View Full Details" → copy the FeatureServer URL from the API section
3. Confirm public access: `python detect_fields.py --url <URL>` — if it returns a field map, it's public
4. Add to this registry

## Confirmed Public Services

| County | State | FeatureServer Layer URL | Acres Field | Notes |
|--------|-------|------------------------|-------------|-------|
| Isle of Wight | VA | `https://services7.arcgis.com/hPGyuBCaFm583AVs/arcgis/rest/services/TaxParcels/FeatureServer/0` | `acreage` | Full field set; deed date as epoch ms |

## Known Token-Required Services (Skip)

| County | State | Reason |
|--------|-------|--------|
| Augusta | VA | Token required — `services6.arcgis.com` |
| Pittsylvania | VA | Token required — `services2.arcgis.com` |

## ArcGIS Hub Search Tips

- Search ArcGIS Online: `https://www.arcgis.com/home/search.html?q=tax+parcels+{state}&t=content`
- Filter by: Content Type = Feature Layer, Owner = county/government
- Look for items tagged: parcels, tax, cadastral, land records
- Avoid services on `services6.arcgis.com` — frequently token-gated
- Prefer services on `services7.arcgis.com` or `services1.arcgis.com` — more often public

## Field Coverage by County

Not every county exposes all canonical fields. The scorer handles missing fields gracefully
(missing = signal not fired). Priority fields for maximum signal coverage:

| Canonical Field | Signal It Enables |
|----------------|-------------------|
| `mail_state` | out_of_state_owner |
| `mail_address` + `site_address` | absentee_owner |
| `legal_start` | long_ownership |
| `class_desc` or `prop_desc` | vacant_land |
| `assessed_value` + `acres` | low_value_per_acre |
| `owner2` | multiple_owners |
| `owner1` | estate_or_trust |
