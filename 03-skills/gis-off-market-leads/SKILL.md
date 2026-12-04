---
name: gis-off-market-leads
description: Generate prioritized off-market land lead lists from public county ArcGIS GIS parcel data. Pulls 5–100 acre rural parcels from any publicly accessible ArcGIS FeatureServer REST endpoint, auto-detects field mappings, applies a 7-signal distress scoring model (absentee owner, out-of-state owner, long ownership, vacant land, low $/acre, multiple owners, estate/trust), tiers leads 1–4, and produces ranked CSVs with signal analysis charts. Use when asked to find off-market land leads, build a seller list, pull GIS parcel data, or identify motivated land sellers from county records. No paid data sources required — public GIS only.
---

## Location rule — read first

This skill is not limited to a fixed state, county, city, or market.

1. On first use, check the current project or deal record for its location: state or province, county or equivalent, municipality, parcel or project address, and jurisdiction.
2. If no location is recorded, ask the user for the location before doing location-specific work.
3. Use the location from the current project or deal for that work only. When the project or deal changes, confirm the new location instead of carrying the old one forward.
4. Verify current local law, ordinance, agency process, data source, fees, and benchmarks for that location from primary sources. Examples, directories, and prior-market notes in this skill are finding aids only, not limits and not proof for a new location.
5. Record the location, source, and date on every output. Mark anything that cannot be traced to a source as unverified.


# GIS Off-Market Land Leads

Generate ranked off-market land seller lists from public county ArcGIS REST services.
No paid data. No LLMs. Source of truth: county tax assessor records only.

## Workflow

```
1. Find a public county GIS endpoint      →  references/county-registry.md
2. Detect field mappings                  →  scripts/detect_fields.py
3. Fetch parcels                          →  scripts/fetch_parcels.py
4. Score + tier leads                     →  scripts/score_leads.py
5. (Optional) Filter by legal description →  scripts/filter_by_legal_desc.py
6. (Optional) Visualize                   →  scripts/visualize_leads.py
```

---

## Step 1 — Find a Public County Endpoint

Check `references/county-registry.md` first. If the county is not listed:

1. Search: `{County} {State} GIS open data parcels`
2. Find the ArcGIS Hub page → Tax Parcels dataset → copy the FeatureServer layer URL
3. Confirm it's public (no token) by running `detect_fields.py`
4. If it returns a field map → add it to the registry. If it returns an error → skip.

---

## Step 2 — Detect Field Mappings

```bash
python skills/gis-off-market-leads/scripts/detect_fields.py \
  --url "<FeatureServer layer URL>" \
  > field_map.json
```

Outputs a JSON file mapping canonical names → county field names.
If the service requires a token, the script exits with code 1 — skip that county.

Read `references/signal-definitions.md` to understand which canonical fields drive which signals.

---

## Step 3 — Fetch Parcels

```bash
python skills/gis-off-market-leads/scripts/fetch_parcels.py \
  --url "<FeatureServer layer URL>" \
  --acres-field "<value of 'acres' key in field_map.json>" \
  --min-acres 5 \
  --max-acres 100 \
  --out-fields "*" \
  --output parcels_raw.json
```

Handles pagination automatically. Prints progress to stderr.
Adjust `--min-acres` / `--max-acres` for different investment strategies.

---

## Step 4 — Score and Tier Leads

```bash
python skills/gis-off-market-leads/scripts/score_leads.py \
  --input parcels_raw.json \
  --field-map field_map.json \
  --county "{County Name}" \
  --state "{State Abbreviation}" \
  --output leads.csv
```

Produces a CSV sorted by tier (1 = best), then score descending, then ownership years descending.

**Output columns:** tier, signal_score, signals, county, state, parcel_id, property_address,
owner_name_1, owner_name_2, mailing_address, mailing_city, mailing_state, mailing_zip,
acres, land_class, zoning, land_value, assessed_value, ownership_start_date, ownership_years

---

## Step 5 — Filter by Legal Description (Optional)

Keeps only parcels whose `prop_desc` (fallback: `land_class`) matches subdivision-style
keywords: Lots, Lts, Tracts, Trs, Blocks, Blks, All — both as contained substrings and
as leading words. Deduplicates on `parcel_id + county` before writing output.

```bash
python skills/gis-off-market-leads/scripts/filter_by_legal_desc.py \
  --input leads.csv \
  --output leads_subdivisions.csv
```

Optional flags:
- `--county "Isle of Wight"` — restrict to one county
- `--tier 1` — restrict to one tier
- `--min-score 3` — minimum signal score

**Note:** `prop_desc` must be present in the scored CSV. This requires `score_leads.py`
version ≥ 2 (which includes `prop_desc` as an output column). If `prop_desc` is empty
for a county, the filter falls back to `land_class` automatically.

---

## Step 6 — Visualize (Optional)

```bash
python skills/gis-off-market-leads/scripts/visualize_leads.py \
  --input leads.csv \
  --output-dir ./charts/
```

Produces two dark-theme PNG charts:
- `signal_analysis.png` — tier distribution + signal frequency
- `acreage_distribution.png` — acreage histogram by tier

---

## Multi-County Runs

Run steps 2–4 for each county, then combine CSVs:

```python
import pandas as pd, glob
df = pd.concat([pd.read_csv(f) for f in glob.glob("leads_*.csv")])
df.sort_values(["tier", "signal_score"], ascending=[True, False]).to_csv("all_leads.csv", index=False)
```

Then run `visualize_leads.py` on the combined file.

---

## Delivering Results

Attach these files to the result message:
1. `{county}_tier1_leads.csv` — Tier 1 only (immediate outreach)
2. `{county}_priority_leads.csv` — Tier 1+2 combined
3. `{county}_all_leads.csv` — All tiers
4. `charts/signal_analysis.png`
5. `charts/acreage_distribution.png`

Include a summary table: total parcels, count per tier, top signals, acreage range.

---

## Reference Files

- `references/county-registry.md` — Verified public endpoints; how to find new ones
- `references/signal-definitions.md` — Signal logic, scoring rules, tier definitions

## Scripts Summary

| Script | Input | Output | Purpose |
|--------|-------|--------|---------|
| `detect_fields.py` | FeatureServer URL | `field_map.json` | Probe service; map fields |
| `fetch_parcels.py` | URL + field map | `parcels_raw.json` | Paginated parcel pull |
| `score_leads.py` | raw JSON + field map | `leads.csv` | 7-signal score + tier |
| `filter_by_legal_desc.py` | `leads.csv` | filtered CSV | Legal desc keyword filter + dedup |
| `visualize_leads.py` | `leads.csv` | 2× PNG charts | Signal + acreage charts |
