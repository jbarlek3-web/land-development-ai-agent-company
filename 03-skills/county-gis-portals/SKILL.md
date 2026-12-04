# County GIS Portal Reference

## Location rule — read first

This skill is not limited to a fixed state, county, city, or market.

1. On first use, check the current project or deal record for its location: state or province, county or equivalent, municipality, parcel or project address, and jurisdiction.
2. If no location is recorded, ask the user for the location before doing location-specific work.
3. Use the location from the current project or deal for that work only. When the project or deal changes, confirm the new location instead of carrying the old one forward.
4. Verify current local law, ordinance, agency process, data source, fees, and benchmarks for that location from primary sources. Examples, directories, and prior-market notes in this skill are finding aids only, not limits and not proof for a new location.
5. Record the location, source, and date on every output. Mark anything that cannot be traced to a source as unverified.



This reference covers known portal URLs, APN format patterns, and query strategies for US counties. Consult this file during Step 2 of the property-lookup workflow.

## How to Use This File

1. Identify the state and county from GPS coordinates (via Census Geocoder) or APN format.
2. Find the county in the tables below.
3. Use the listed portal URL and query pattern.
4. If the county is not listed, use the **Generic Discovery Strategy** at the bottom.

---

## South Carolina

### APN Format (SC)
SC counties use a TMS (Tax Map System) number, typically formatted as:
`XXX-XX-XX-XXX` (map-block-parcel) or a continuous numeric string.

| County | Portal Type | URL | Query Pattern |
|---|---|---|---|
| Charleston | ArcGIS REST | `https://services1.arcgis.com/Hp6G80Pky0om7QvQ/arcgis/rest/services/Charleston_County_Parcels/FeatureServer/0` | `/query?where=TMS='{apn}'&outFields=*&f=json` |
| Charleston | Tax Assessor | `https://www.charlestoncounty.org/departments/assessor/` | Search by TMS or address |
| Berkeley | GIS Portal | `https://gis.berkeleycountysc.gov/` | ArcGIS portal — search by parcel |
| Berkeley | Tax Assessor | `https://www.berkeleycountysc.gov/dept/assessor` | Owner/parcel search |
| Dorchester | ArcGIS | `https://gis.dorchestercounty.net/` | Parcel viewer — search by parcel ID |
| Dorchester | Tax Assessor | `https://www.dorchestercounty.net/government/departments/assessor` | Search by parcel or owner |
| Horry | GIS Portal | `https://gis.horrycounty.org/` | Parcel search by PIN |
| Horry | Tax Assessor | `https://www.horrycounty.org/Departments/Assessor` | Search by PIN or owner |
| Richland | GIS Portal | `https://gis.richlandcountysc.gov/` | Parcel viewer |
| Richland | Tax Assessor | `https://www.richlandcountysc.gov/Government/Departments/Assessor` | Search by TMS |
| Lexington | GIS Portal | `https://gis.lex-co.sc.gov/` | Parcel viewer |
| Greenville | GIS Portal | `https://gis.greenvillesc.gov/` | Parcel viewer |
| Spartanburg | Tax Assessor | `https://www.spartanburgcounty.org/government/departments/assessor` | Search by parcel |

**SC State-Level Resource:**
- SC Public Access: `https://www.sctax.org/` — statewide property tax search

---

## Tennessee

### APN Format (TN)
TN counties use a map-group-parcel format, e.g., `123 456.78` or `123-4-56.78`.

| County | Portal Type | URL | Query Pattern |
|---|---|---|---|
| Davidson (Nashville) | ArcGIS REST | `https://services2.arcgis.com/HdTo6HJqh92wn4D8/arcgis/rest/services/Parcel_Data/FeatureServer/0` | `/query?where=PARCELID='{apn}'&outFields=*&f=json` |
| Davidson | Tax Assessor | `https://www.padctn.org/` | Search by parcel or owner |
| Shelby (Memphis) | Tax Assessor | `https://www.assessor.shelby.tn.us/` | Search by parcel ID |
| Knox (Knoxville) | GIS Portal | `https://gis.knoxplanning.org/` | Parcel viewer |
| Knox | Tax Assessor | `https://www.knoxcounty.org/assessor/` | Search by parcel |
| Hamilton (Chattanooga) | GIS Portal | `https://www.hamiltontn.gov/GIS/` | Parcel viewer |
| Williamson | Tax Assessor | `https://www.williamsoncounty-tn.gov/assessor` | Search by parcel |
| Rutherford | GIS Portal | `https://gis.rutherfordcountytn.gov/` | Parcel viewer |

**TN State-Level Resource:**
- TN Comptroller TPAD: `https://tpad.cot.tn.gov/` — statewide parcel viewer and tax data

---

## North Carolina

### APN Format (NC)
NC counties use a PIN (Parcel Identification Number), often formatted as `XXXX-XX-XXXXXX`.

| County | Portal Type | URL | Query Pattern |
|---|---|---|---|
| Mecklenburg (Charlotte) | ArcGIS REST | `https://maps.mecklenburgcountync.gov/meckproperty/` | Search by PIN or address |
| Wake (Raleigh) | GIS Portal | `https://www.wake.gov/departments-agencies/tax-administration/real-estate-search` | Search by PIN |
| Guilford (Greensboro) | Tax Assessor | `https://www.guilfordcountync.gov/our-county/tax/real-estate-search` | Search by PIN |
| Forsyth (Winston-Salem) | GIS Portal | `https://www.forsyth.cc/tax/search.aspx` | Search by PIN |
| Durham | GIS Portal | `https://www.dconc.gov/government/departments-f-z/tax-administration/real-property-records-search` | Search by PIN |
| Buncombe (Asheville) | Tax Assessor | `https://www.buncombecounty.org/governing/depts/tax/real-property-search.aspx` | Search by PIN |

**NC State-Level Resource:**
- NC OneMap Parcel Viewer: `https://www.nconemap.gov/` — statewide GIS data

---

## Florida

### APN Format (FL)
FL counties use a parcel number, often formatted as `XX-XX-XX-XXXXXXX-XXXXXXX`.

| County | Portal Type | URL | Query Pattern |
|---|---|---|---|
| Miami-Dade | Property Appraiser | `https://www.miamidade.gov/pa/` | Search by folio (parcel) number |
| Broward | Property Appraiser | `https://www.bcpa.net/` | Search by parcel ID |
| Palm Beach | Property Appraiser | `https://www.pbcgov.com/papa/` | Search by parcel ID |
| Hillsborough (Tampa) | Property Appraiser | `https://www.hcpafl.org/` | Search by parcel ID |
| Orange (Orlando) | Property Appraiser | `https://www.ocpafl.org/` | Search by parcel ID |
| Duval (Jacksonville) | Property Appraiser | `https://www.coj.net/departments/property-appraiser` | Search by RE number |

---

## Georgia

### APN Format (GA)
GA counties use a parcel ID, often formatted as `XXXX-XXXX-XXXX` or map-block-lot.

| County | Portal Type | URL | Query Pattern |
|---|---|---|---|
| Fulton (Atlanta) | Tax Assessor | `https://www.fultonassessor.org/` | Search by parcel ID |
| DeKalb | Tax Assessor | `https://www.dekalbcountyga.gov/tax-assessors-office/` | Search by parcel ID |
| Gwinnett | Tax Assessor | `https://www.gwinnettassessor.manatron.com/` | Search by parcel ID |
| Cobb | Tax Assessor | `https://www.cobbtax.org/` | Search by parcel ID |
| Chatham (Savannah) | GIS Portal | `https://gis.chathamcounty.org/` | Parcel viewer |

---

## Texas

### APN Format (TX)
TX counties use a CAD (Central Appraisal District) account number.

| County | Portal Type | URL | Query Pattern |
|---|---|---|---|
| Harris (Houston) | HCAD | `https://hcad.org/property-search/` | Search by account or address |
| Dallas | DCAD | `https://www.dallascad.org/` | Search by account or address |
| Tarrant (Fort Worth) | TCAD | `https://www.tad.org/` | Search by account |
| Travis (Austin) | TCAD | `https://www.traviscad.org/` | Search by account |
| Bexar (San Antonio) | BCAD | `https://www.bcad.org/` | Search by account |

---

## Generic Discovery Strategy

If the county is not listed above, use this process:

### Step 1 — Find the Portal
Search using Firecrawl or browser:
```
"{county name} county GIS parcel viewer"
"{county name} county tax assessor property search"
"{county name} county property appraiser"
```

### Step 2 — Check for ArcGIS REST API
Many counties use Esri ArcGIS. Look for URLs containing:
- `/arcgis/rest/services/`
- `/FeatureServer/`
- `/MapServer/`

Test the REST endpoint:
```
{base_url}/arcgis/rest/services/?f=json
```

### Step 3 — Query the ArcGIS Service
Once you find the parcel layer:
```
# By APN/parcel ID
{layer_url}/query?where=PARCEL_ID='{apn}'&outFields=*&f=json

# By GPS point
{layer_url}/query?geometry={lon},{lat}&geometryType=esriGeometryPoint&spatialRel=esriSpatialRelIntersects&inSR=4326&outFields=*&f=json
```

Common field name variants for parcel ID:
`PARCEL_ID`, `PARID`, `APN`, `PIN`, `GPIN`, `TMS`, `FOLIO`, `ACCT`, `OBJECTID`

### Step 4 — Fallback to Scraping
If no REST API is available, use Firecrawl to scrape the assessor's web portal:
```bash
# Discover the site structure
manus-mcp-cli tool call firecrawl_map --server firecrawl --input '{"url": "<assessor_url>"}'

# Scrape a specific property page
manus-mcp-cli tool call firecrawl_scrape --server firecrawl --input '{"url": "<property_url>", "formats": ["markdown"]}'
```

---

## Common ArcGIS Service URL Patterns

| Pattern | Example |
|---|---|
| County hosted | `https://services.arcgis.com/{org_id}/arcgis/rest/services/{layer}/FeatureServer/0` |
| County self-hosted | `https://gis.{county}county.gov/arcgis/rest/services/Parcels/FeatureServer/0` |
| State hosted | `https://services.arcgis.com/{state_org}/arcgis/rest/services/Statewide_Parcels/FeatureServer/0` |
| ArcGIS Online | `https://{org}.maps.arcgis.com/` |

---

## State-Level Parcel Resources

| State | Resource | URL |
|---|---|---|
| SC | SC Public Access | `https://www.sctax.org/` |
| TN | TPAD Parcel Viewer | `https://tpad.cot.tn.gov/` |
| NC | NC OneMap | `https://www.nconemap.gov/` |
| FL | FL Dept of Revenue | `https://floridarevenue.com/property/` |
| GA | GA Superior Court Clerks | `https://www.gsccca.org/search` |
| TX | TX Comptroller | `https://comptroller.texas.gov/taxes/property-tax/` |
| VA | VA Dept of Taxation | `https://www.tax.virginia.gov/real-property` |
| AL | AL Dept of Revenue | `https://www.revenue.alabama.gov/property-tax/` |
| MS | MS Dept of Revenue | `https://www.dor.ms.gov/property-tax` |
| AR | AR Assessment Coord Dept | `https://www.arkansas.gov/acd/` |
| LA | LA Tax Commission | `https://www.latax.state.la.us/` |
