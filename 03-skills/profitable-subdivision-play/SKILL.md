---
name: profitable-subdivision-play
description: "Evaluate whether a parcel is likely to be a profitable subdivision play for major U.S. homebuilder-style development. Scores parcels across 7 weighted categories (0-100), identifies fatal flaws, classifies the best buyer profile (large production builder-style / national builder-developer-style / asset-light builder-style / local developer), and returns a value-creation path. Use when screening raw land, infill sites, farm assemblies, or agricultural-to-residential conversion opportunities for subdivision profitability."
---

## Location rule — read first

This skill is not limited to a fixed state, county, city, or market.

1. On first use, check the current project or deal record for its location: state or province, county or equivalent, municipality, parcel or project address, and jurisdiction.
2. If no location is recorded, ask the user for the location before doing location-specific work.
3. Use the location from the current project or deal for that work only. When the project or deal changes, confirm the new location instead of carrying the old one forward.
4. Verify current local law, ordinance, agency process, data source, fees, and benchmarks for that location from primary sources. Examples, directories, and prior-market notes in this skill are finding aids only, not limits and not proof for a new location.
5. Record the location, source, and date on every output. Mark anything that cannot be traced to a source as unverified.


# Profitable Subdivision Play Evaluator

Evaluate whether a parcel is likely to be a profitable subdivision play for major U.S. homebuilder-style development. Returns a profitability verdict, a 0-100 score, a fatal flaws list, and a value-creation path.

---

## Why This Works

Three builder reference patterns anchor the scoring model:

**large production builder / Clovis Infill:** Strongest profile when the site is flat, rectangular, fully fronted on public roads, outside major flood or wetland constraints, and already positioned for dense single-family entitlement efficiency.

**national builder-developer / Weatherwood:** Even irregular mega-tracts can work when scale is large enough to absorb drainage, school, collector-road, and engineered foundation costs — especially when the product mix uses narrow lots at high volume.

**asset-light builder / example tract:** Optioned or assembled tracts can still be viable, but legal access, environmental overlays, and winding-road geometry push infrastructure cost and execution risk upward.

---

## Scoring Model (0-100)

### 1. Net Yield Efficiency — 25 pts

Measures how much gross acreage converts into saleable lots and whether zoning supports builder-relevant density.

| Range | Criteria |
|-------|----------|
| 22-25 | Net buildable > 80% of gross; zoning supports efficient detached or attached lot yield |
| 16-21 | Net buildable 65-80%; some land lost to drainage, buffers, stormwater, school carve-outs, or irregular geometry |
| 8-15 | Net buildable 50-65% or density constraints reduce final lot count |
| 0-7 | < 50% net efficiency, oversized lots required, or severe conservation land loss |

### 2. Geometry and Circulation Efficiency — 15 pts

Measures whether site shape allows a short, economical internal street network.

| Range | Criteria |
|-------|----------|
| 13-15 | Rectangular or clean polygon; multiple frontage edges; no flag access; internal grid or modified grid feasible |
| 9-12 | Minor irregularity but still block-efficient |
| 4-8 | Composite or jagged shape requiring curved streets, dead-end segments, or inefficient block depth |
| 0-3 | Severed tract, narrow neck access, easement dependence, or fragmented assembly |

### 3. Access and Frontage Certainty — 15 pts

Assesses whether entitlement-ready legal and physical access already exists.

| Range | Criteria |
|-------|----------|
| 13-15 | Direct frontage on public roads with at least two practical access points |
| 9-12 | One strong frontage plus second access achievable |
| 4-8 | Access depends on off-site easements, neighboring cooperation, or limited curb-cut opportunities |
| 0-3 | Landlocked or litigation-heavy access path |

### 4. Entitlement Alignment — 15 pts

Evaluates current zoning and difficulty of reaching target product.

| Range | Criteria |
|-------|----------|
| 13-15 | Already in residential designation or in city growth path with clear rezone/annexation precedent |
| 9-12 | Rezone needed but consistent with surrounding land-use trend |
| 4-8 | Rezone or comprehensive plan amendment needed with political or compatibility friction |
| 0-3 | Target density inconsistent with adopted land use or strong local opposition likely |

### 5. Topography and Grading Burden — 10 pts

Estimates grading complexity and retaining risk.

| Range | Criteria |
|-------|----------|
| 9-10 | Mostly 0-5% slopes; little retaining; routine pad and roadway grading |
| 6-8 | Some 5-10% areas; minor terracing or stepped pads needed |
| 3-5 | Broad slope management, balancing difficulty, retaining walls, or erosion controls become material |
| 0-2 | Steep terrain or unstable grading conditions |

### 6. Soils and Foundation Risk — 10 pts

Checks whether the dirt supports low-cost production foundations.

| Range | Criteria |
|-------|----------|
| 9-10 | Stable, well-drained soils; slab-on-grade or standard footings feasible |
| 6-8 | Moderate soil issues manageable with normal engineering |
| 3-5 | Shrink-swell clay, low perc, groundwater, or waterproofing burden adds cost |
| 0-2 | Severe geotechnical conditions or expensive foundation systems required across much of the site |

### 7. Environmental and Overlay Drag — 10 pts

Measures value lost to wetlands, hydric soils, buffers, floodplain, watershed rules, or conservation areas.

| Range | Criteria |
|-------|----------|
| 9-10 | Minimal environmental loss area and no severe overlays |
| 6-8 | Some buffers or drainage corridors, but can be designed into amenities or stormwater systems |
| 3-5 | Moderate wetlands, hydric soils, creek corridors, or historic overlays materially shrink net yield |
| 0-2 | Major permit dependency, mitigation cost, or unbuildable conservation burden |

---

## Gating Rules

Downgrade the parcel regardless of raw score if any of these are true:

- No defensible legal access
- Off-site utility extension cost destroys gross margin
- Yield is too low to offset raw land basis and horizontal costs
- Wetlands, conservation, or floodplain consume the center of the tract instead of the edges
- Soil or slope conditions require premium foundation or retaining solutions on a large share of lots
- Political path to rezoning is speculative rather than evidenced

---

## Decision Bands

| Score | Verdict |
|-------|---------|
| 85-100 | **Strong** — builder-ready or near-builder-ready; usually attractive to national or regional production builders |
| 70-84 | **Moderate** — can work with correct basis, product, and entitlement execution |
| 55-69 | **Marginal** — only works with cheap basis, special structuring, or niche product |
| Below 55 | **Avoid** — unless there is a major hidden catalyst |

---

## Margin Logic Overlay

After scoring, run this second check. Profit is likely only if **all three** hold:

1. Land basis per finished lot is compatible with the local new-home price band.
2. Horizontal development cost per lot is not being destroyed by road length, drainage burden, or utility extensions.
3. Foundation and environmental surprises are limited enough that contingency does not erase developer spread.

---

## Buyer-Pattern Cheat Sheet

| Profile | Best Fit |
|---------|----------|
| **large production builder-style** | Smaller to mid-size infill or edge-of-city site; clean shape; flat grade; clear frontage; municipal utilities; fast entitlement certainty; efficient single-family yield |
| **national builder-developer-style** | Very large suburban tract; enough acreage to absorb drainage, schools, amenity land, and collector roads while still producing large lot volume |
| **asset-light builder-style** | Tract where risk can be shifted through options, phased takedowns, or a master-developer structure; especially when overlays or legal complexity exist |
| **Local developer only** | Too small, too irregular, too rural, or too engineering-heavy for a national builder; may work for a smaller operator with local knowledge |

---

## Required Output Format

```
Parcel Verdict
  Verdict: Strong / Moderate / Marginal / Avoid
  Total score: X/100
  Likely buyer profile: [large production builder-style / national builder-developer-style / asset-light builder-style / local developer only]

Category Scores
  Net yield efficiency: X/25
  Geometry and circulation: X/15
  Access and frontage: X/15
  Entitlement alignment: X/15
  Topography and grading: X/10
  Soils and foundation: X/10
  Environmental drag: X/10

Fatal Flaws
  [List only true deal-killers or major spread killers]

Value-Creation Path
  Rezone path:
  Access fix:
  Utility strategy:
  Product strategy:
  Stormwater/open-space strategy:
```

---

## Quick-Use Prompt Template

```
Score this parcel as a subdivision play using the Profitable Subdivision Play Evaluator. Give me:
- Gross acreage and estimated net buildable acreage
- Estimated lot yield and density fit
- Score by category
- Fatal flaws
- Value-engineering ideas
- Final verdict

Parcel facts: [paste parcel facts]
```

---

## Rule-of-Thumb Interpretation

Flat + rectangular + direct frontage + residential entitlement momentum usually beats raw acreage alone. Huge acreage can overcome irregularity, but only if the market supports narrow-lot throughput and the site has scalable infrastructure logic. Complex access and environmental overlays can turn a visually attractive farm assemblage into a low-spread deal unless basis is deeply discounted.
