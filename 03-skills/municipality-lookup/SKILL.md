---
name: municipality-lookup
description: Lookup state-level planning, zoning, building code, stormwater, and utility framework data for all 50 US states. Use when researching municipality regulations, identifying the governing authority for subdivisions, finding state building codes, or looking up NPDES stormwater permit requirements. All data is UNVERIFIED reference material — verify per deal against the live ordinance or agency source before relying on it.
---

## Location rule — read first

This skill is not limited to a fixed state, county, city, or market.

1. On first use, check the current project or deal record for its location: state or province, county or equivalent, municipality, parcel or project address, and jurisdiction.
2. If no location is recorded, ask the user for the location before doing location-specific work.
3. Use the location from the current project or deal for that work only. When the project or deal changes, confirm the new location instead of carrying the old one forward.
4. Verify current local law, ordinance, agency process, data source, fees, and benchmarks for that location from primary sources. Examples, directories, and prior-market notes in this skill are finding aids only, not limits and not proof for a new location.
5. Record the location, source, and date on every output. Mark anything that cannot be traced to a source as unverified.


# Municipality Lookup

State-level planning, zoning, building-code, and stormwater reference for all 50 US states, backed by `references/50_state_data.json` and the `scripts/lookup_state.py` lookup script. This is the instant 50-state regulatory lookup that Site Research step 33 assumes exists. It answers state-framework questions only; it does not answer municipality-level questions, and it never replaces the per-deal ordinance read.

## Source and status

- Source: Drive package `municipality-lookup.skill` (folder "Real Estate Skills", modified Oct 19, 2026), adopted Nov 16, 2026 with the corrections listed below.
- **Status: UNVERIFIED.** The source package claimed a "verified dataset" with no source citations, no as-of date, and no verification log. That claim was false and has been removed. Every row in the JSON is unverified until checked against the live ordinance or agency source for the deal at hand. The dataset entries themselves are undated; the only date attached to them is the source package date above.
- Known defects were found on review and fixed where a correction was certain (see "Corrections applied"). Unfixed items are listed under "Still to verify" — treat them as open questions, not facts.

## Corrections applied on adoption

1. **LEGEND row deleted.** The source JSON had 51 records; the 51st was a legend row (`State` starting "LEGEND: Building Code …", every other field null). It is removed. The file now has exactly 50 state records. (The legend row also crashed the lookup script on any query that reached it, because its null `Abbr` field has no `.lower()` — deleting it fixes that crash, and the script now also guards null fields.)
2. **Tennessee row corrected.** The source said Building Code "Statewide", "IBC 2021/IRC 2021". That contradicts the standing position: Tennessee has NO mandatory statewide residential building code for single-family dwellings (TDCI voluntary opt-in program; T.C.A. §68-126-201). The TN row now says so. State the TN code warning on every TN report before the permit path.
3. **Pennsylvania citation corrected.** The source PA planning-law cite read "PA MPC Act 247; IC 36-7-4 equivalent" — IC 36-7-4 is an Indiana Code citation pasted into the PA row. It now reads "PA MPC Act 247" only.
4. **"Verified dataset" claim stripped.** The source SKILL.md called this a verified dataset. It is not. All output from this skill carries the unverified status in this file.
5. **Placeholder permit numbers flagged, not fixed.** 30 of the 50 rows carry a generic Construction General Permit value of the form "<state> CGP" (e.g. "PA NPDES CGP", "MD CGP", "MS CGP") or a generic label ("Iowa GP #2", "IN CSGP"). Those are placeholders, not permit numbers. They are left in place, labeled here as placeholders, because inventing the real numbers would be worse. Verify the real permit number against the state agency or EPA before citing one. The TN (TNR100000) and NC (NCG010000) values match the numbers Site Research already carries — still verify per deal.
6. **Stale paths fixed.** The source examples pointed at `/home/ubuntu/skills/municipality-lookup/...`. Examples below use this skill's installed location.
7. **Firecrawl dependency removed.** The source pointed at a `firecrawl_search` MCP tool for deep dives. That dependency is dropped; verification goes to the live ordinance/agency source directly (see Guardrails).

## Still to verify (do not rely on these until checked)

- Illinois NPDES status: the IL row says construction NOIs go direct to EPA via NeT ("Direct (construction NOI to EPA NeT)"). Check against the current EPA delegation list.
- North Carolina permit-number spelling: this JSON spells it `NCG010000`; Site Research step 32 spells it `NCGO10000`. One of them is a typo. Verify against NC DEQ before citing.
- Every other row: spot-check TN and NC first (the operating markets), then any state before it is used on a live deal.

## Usage

Run the lookup script with the state name or 2-letter abbreviation:

```bash
python3 ~/workspace/custom-skills/municipality-lookup/scripts/lookup_state.py "Texas"
```

```bash
python3 ~/workspace/custom-skills/municipality-lookup/scripts/lookup_state.py "TX"
```

JSON output for programmatic use:

```bash
python3 ~/workspace/custom-skills/municipality-lookup/scripts/lookup_state.py "CA" --json
```

Partial-name queries work when they match exactly one state; ambiguous partial matches list the matches and exit without a result. The script is stdlib-only, reads only the sibling JSON file, and makes no network calls.

## Understanding the data fields

- **Subdivision Authority**: which level of government reviews subdivisions. *Note: in states like CT, RI, and MA, county government is abolished or weak, so authority is strictly municipal.*
- **Building Code (Statewide vs. Local)**:
  - `Statewide`: a single mandatory code applies to all jurisdictions (e.g., CA, PA, NY).
  - `Local`: municipalities individually adopt codes, or there is no statewide residential code (e.g., TX, IL, TN).
- **NPDES (Delegated vs. Direct)**:
  - `Delegated`: the state environmental agency (e.g., TCEQ, DEP) issues the stormwater permit.
  - `Direct`: the EPA issues the permit directly because the state is not authorized (e.g., NH, MA, NM).
- **Key Special Notes**: warnings about regulatory hurdles like coastal zones, tribal lands, or unique state laws that supersede local zoning. Read them; do not skip them.

## Guardrails

- **Unverified until verified.** Never present a row's contents as confirmed. On any deliverable, tag lookup results per Site Research evidence-tag discipline and name the live source they were checked against — or mark them unverified and say so.
- **State framework only.** This lookup never answers "who zones this address" or what a specific municipality requires. Municipality-level work goes through the Site Research regulatory-library method (per-deal ordinance read, county → municipality → zoning sequence). PA zoning is always the municipality (2,559 of them); counties handle SALDO, stormwater, and building code — never zoning.
- **The per-deal ordinance read governs.** This index accelerates jurisdiction work; it never settles a verdict. If the lookup and the live ordinance disagree, the ordinance wins and the disagreement is flagged, not smoothed over.
- **Research only.** This skill performs no outreach, pricing, or scoring. It has no pricing formula, no buyer framing, and no contact automation. This lookup does not authorize outreach in any location; outreach requires the Human Owner approval and contact rules for the current project location.
- **No invented data.** If a field is a placeholder, say it is a placeholder. If a value is missing, say it is missing. Never fill a gap from memory or from another state's row.
