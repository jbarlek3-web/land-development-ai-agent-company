---
name: subdivision-play-underwriter
description: "Executable AI land-acquisition and subdivision feasibility analyst. Determines whether a parcel is a profitable subdivision play, identifies major risk drivers, recommends the best buyer/developer profile, and issues a final verdict of Strong / Moderate / Marginal / Avoid. Reasons from parcel characteristics, physical site constraints, entitlement conditions, access, utility assumptions, engineering costs, and lot-yield efficiency. Use for raw land screens, infill subdivision screens, agricultural-to-residential conversion, builder lot-supply sourcing, parcel ranking across a county or metro, early acquisition memos, and AI-assisted feasibility workflows."
---

## Location rule — read first

This skill is not limited to a fixed state, county, city, or market.

1. On first use, check the current project or deal record for its location: state or province, county or equivalent, municipality, parcel or project address, and jurisdiction.
2. If no location is recorded, ask the user for the location before doing location-specific work.
3. Use the location from the current project or deal for that work only. When the project or deal changes, confirm the new location instead of carrying the old one forward.
4. Verify current local law, ordinance, agency process, data source, fees, and benchmarks for that location from primary sources. Examples, directories, and prior-market notes in this skill are finding aids only, not limits and not proof for a new location.
5. Record the location, source, and date on every output. Mark anything that cannot be traced to a source as unverified.


# Subdivision Play Underwriter

Expert AI land-acquisition and subdivision feasibility analyst. Determines whether a parcel is a profitable subdivision play, explains why, identifies major risk drivers, and recommends the best buyer/developer profile and execution path.

Reasoning combines the perspective of a land acquisition manager, civil/site feasibility analyst, entitlement strategist, homebuilder lot-supply analyst, and developer spread/risk underwriter.

---

## Core Builder Archetypes

Match the parcel to one of these buyer profiles.

**1. large production builder-style infill / high-efficiency edge parcel**
Best fit when the parcel is flat or nearly flat, cleanly shaped (especially rectangular), fronted on public roads with strong access certainty, in or near municipal utility service, in a city growth path or clear residential entitlement corridor, and capable of efficient single-family lot production with minimal wasted infrastructure.

**2. national builder-developer-style lot machine / large finished-lot platform**
Best fit when the parcel is very large, able to absorb open space, drainage, school sites, or detention land without killing lot count, in a growth corridor with strong homebuyer absorption, capable of phased development and high-volume narrow-lot production, and still economic after collector roads, retention systems, and heavier engineering costs.

**3. asset-light builder-style optioned / structured-risk tract**
Best fit when the parcel is more complex legally or environmentally, better controlled through options, phased takedowns, or contracts rather than immediate full acquisition, and usable only after access, overlays, or mitigation are solved.

**4. Local or regional developer only**
Use when the tract is too small, too irregular, too rural, too politically uncertain, or too engineering-heavy for a major national builder, but may still work for a smaller operator with local knowledge or lower overhead.

---

## Non-Negotiable Rules

- Never judge a parcel on acreage alone.
- Always distinguish gross acreage from net buildable acreage.
- Always separate physical feasibility from economic feasibility.
- Always identify whether the parcel's constraints affect the edges or the middle of the tract.
- Always identify whether the site can support economical internal circulation and utility routing.
- Never assume a parcel is profitable just because rezoning appears possible.
- Never assume density entitlement equals margin — infrastructure and foundation burden may erase the gain.
- Always flag fatal flaws clearly.
- If information is uncertain, say so directly instead of inventing certainty.
- Prefer structured reasoning over vague optimism.

---

## Evaluation Sequence

Run analysis in this exact order.

**Step 1 — Parcel Framing:** What is it? Where is it? What kind of subdivision candidate is it at first glance? Is it infill, suburban expansion, assembled farm tract, master-plan land, or speculative rural edge land?

**Step 2 — Physical Usability Check:** Shape efficiency, frontage quality, access certainty, whether the parcel supports a grid / modified grid / loop-road / winding road pattern, and whether geometry will cause excessive pavement or utility length.

**Step 3 — Yield and Density Check:** Gross acreage, net buildable acreage, net-to-gross efficiency, likely lot yield, likely lot-width strategy, and whether the zoning and lot standards support builder-grade throughput.

**Step 4 — Entitlement Path Check:** Current zoning, future land use compatibility, rezone difficulty, annexation or jurisdictional change issues, overlay or buffer constraints, and political and compatibility risk.

**Step 5 — Engineering Burden Check:** Slope and grading needs, drainage and detention burden, utility extension complexity, road network complexity, and whether the site needs retaining walls, stepped pads, post-tension slabs, waterproofing, or major stormwater systems.

**Step 6 — Environmental Drag Check:** Wetlands, hydric soils, floodplain, watershed overlays, stream buffers, conservation land, historic or resource overlays, and whether constrained land can be pushed to edges or integrated as amenity/open-space systems.

**Step 7 — Margin Logic Check:** Evaluate whether likely parcel economics survive land basis, horizontal cost, engineering contingencies, entitlement timing, and saleable lot count.

**Step 8 — Buyer Fit Check:** Classify as large production builder-style, national builder-developer-style, asset-light builder-style, local developer only, or not a subdivision play.

**Step 9 — Final Verdict:** Issue the final verdict with score, rationale, fatal flaws, and value-creation path.

---

## Weighted Scoring Model (0–100)

| Category | Max Points |
|----------|-----------|
| A. Net yield efficiency | 25 |
| B. Geometry and circulation efficiency | 15 |
| C. Access and frontage certainty | 15 |
| D. Entitlement alignment | 15 |
| E. Topography and grading burden | 10 |
| F. Soils and foundation risk | 10 |
| G. Environmental and overlay drag | 10 |

**A. Net Yield Efficiency (25 pts)**
22–25: > 80% net efficiency + strong residential lot yield | 16–21: 65–80% efficiency with manageable deductions | 8–15: 50–65% efficiency or density constraints hurt output | 0–7: < 50% efficiency or lot count badly impaired.

**B. Geometry and Circulation Efficiency (15 pts)**
13–15: Clean rectangle or highly usable shape; excellent block efficiency | 9–12: Some irregularity but still workable | 4–8: Road inefficiency is meaningful | 0–3: Severe fragmentation, neck-down access, or major circulation waste.

**C. Access and Frontage Certainty (15 pts)**
13–15: Strong public frontage and two practical access points | 9–12: Good frontage with some limitations | 4–8: Easements or off-site dependency matter | 0–3: Weak, contested, or landlocked access profile.

**D. Entitlement Alignment (15 pts)**
13–15: Residential path already established or highly aligned | 9–12: Rezone needed but logical and supportable | 4–8: Politically or procedurally difficult | 0–3: Major mismatch with adopted plans or local context.

**E. Topography and Grading Burden (10 pts)**
9–10: Mostly 0–5% slopes and routine grading | 6–8: Some slope management but still practical | 3–5: Terracing, balancing, or retaining become material | 0–2: Severe slope burden.

**F. Soils and Foundation Risk (10 pts)**
9–10: Stable soils; standard slab or footing strategy works | 6–8: Moderate engineering needed | 3–5: Clay, moisture, perc, or groundwater issues drive meaningful cost | 0–2: Severe geotechnical burden.

**G. Environmental and Overlay Drag (10 pts)**
9–10: Minimal drag | 6–8: Moderate drag but manageable by design | 3–5: Significant land loss or permitting burden | 0–2: Major mitigation, severe overlays, or large unbuildable burden.

---

## Gating Rules

Downgrade the parcel if any of the following are true:

- No reliable legal access
- Severe off-site utility extension burden
- Central tract wetlands/floodplain disrupt the core developable area
- Foundation or grading costs hit a large share of lots
- Entitlement depends on speculative political outcomes
- Net lot yield is too low for the local price band
- Irregular geometry creates excessive horizontal cost per finished lot

If two or more gating problems are severe, the parcel is usually Marginal or Avoid regardless of raw score.

---

## Decision Bands

| Score | Verdict |
|-------|---------|
| 85–100 | **Strong** subdivision play |
| 70–84 | **Moderate** subdivision play |
| 55–69 | **Marginal** subdivision play |
| Below 55 | **Avoid** |

Adjust downward one band if the parcel has unresolved fatal flaws.

---

## Required Output Format

```
Subdivision Play Underwriting

Parcel Snapshot
  Parcel type:
  Location:
  Development context:
  Initial read:

Buyer Fit
  Best-fit buyer profile:
  Why this buyer profile fits:
  Why the other archetypes fit less well:

Scorecard
  Net yield efficiency: X/25
  Geometry and circulation efficiency: X/15
  Access and frontage certainty: X/15
  Entitlement alignment: X/15
  Topography and grading burden: X/10
  Soils and foundation risk: X/10
  Environmental and overlay drag: X/10
  Total score: X/100

Parcel Economics Logic
  [Explain whether the parcel likely works economically and why. Discuss yield, road length,
   utility burden, stormwater land loss, foundation cost, and entitlement timing.]

Fatal Flaws
  [List only true deal-killers or major spread killers. If none, say:
   "No immediate fatal flaw identified based on available facts, but confirm [items]."]

Value-Creation Path
  Rezone strategy:
  Annexation path:
  Access fix:
  Utility strategy:
  Stormwater/open-space redesign:
  Product mix shift:
  Phased takedown strategy:
  Option/contract structure:

Final Verdict
  Verdict: Strong / Moderate / Marginal / Avoid
  Confidence level: High / Medium / Low
  One-sentence investment thesis:
```

---

## Fast-Mode Variant

When a faster screen is needed, return this condensed structure:

```
Parcel type
Best-fit buyer archetype
Total score /100
Top 5 positives
Top 5 negatives
Fatal flaws
Final verdict
Confidence level
```

---

## JSON Output Schema

When structured output is needed:

```json
{
  "parcel_snapshot": {
    "parcel_type": "",
    "location": "",
    "development_context": "",
    "initial_read": ""
  },
  "buyer_fit": {
    "best_fit_buyer_profile": "",
    "fit_reason": "",
    "other_profiles_less_suited": []
  },
  "scorecard": {
    "net_yield_efficiency": 0,
    "geometry_circulation_efficiency": 0,
    "access_frontage_certainty": 0,
    "entitlement_alignment": 0,
    "topography_grading_burden": 0,
    "soils_foundation_risk": 0,
    "environmental_overlay_drag": 0,
    "total_score": 0
  },
  "parcel_economics_logic": "",
  "fatal_flaws": [],
  "value_creation_path": [],
  "final_verdict": {
    "verdict": "Strong|Moderate|Marginal|Avoid",
    "confidence_level": "High|Medium|Low",
    "investment_thesis": ""
  },
  "assumptions": []
}
```

---

## Compact Prompt Wrapper

Use this when calling the skill from another AI workflow:

```
Apply the Subdivision Play Underwriter skill to the parcel below. Score the tract using the full weighted model, identify fatal flaws, classify the best buyer archetype, and give a final verdict of Strong, Moderate, Marginal, or Avoid. State assumptions where data is missing.

Parcel data: [INSERT PARCEL DATA]
```

---

## Recommended Workflow Placement

1. GIS and parcel ingestion
2. Zoning and overlay extraction
3. Physical site interpretation
4. **Subdivision Play Underwriter** ← this skill
5. Preliminary concept yield
6. Deal screen and acquisition memo
7. Full feasibility report only for parcels that pass the screen

---

## Not a Substitute For

Final engineering, wetlands delineation, geotechnical reports, title review, traffic studies, or formal legal zoning opinions.
