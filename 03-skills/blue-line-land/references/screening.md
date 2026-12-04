# Screening — desk screen, source stack, buildable-area test, field-test brief

## Source stack (free public sources, in the order they are used)

| Source | What to check on each parcel |
|---|---|
| County parcel viewer / GIS | Parcel boundary, owner, zoning, lot size, permit history, floodplain / floodway layer, stormwater control measures where mapped |
| FEMA Flood Map Service Center | FIRM panel, zone (AE / A / X), Base Flood Elevation, floodway hatching; save the FIRMette with the file |
| National Hydrography Dataset (USGS) | The blue line itself — flowline, reach, whether it is modeled from topography or observed; download by state or hydrologic unit from the USGS National Hydrography access page |
| USGS topo / The National Map | Topo blue line, contours, whether the line follows topography rather than an observed channel |
| State prior-determination viewer | Whether a prior determination already exists on this reach, and what it found (see `state-discovery.md`, question 8) |
| County Register of Deeds / Recorder | The easement document itself — holder, width, what it allows, relocation / encroachment / vacation terms |
| Street view and aerial imagery | No open channel, grass lot, inlets / outlets / culvert headwalls, pipe markers, grading scars |
| State assessor / Comptroller property data | Assessor value, ownership, parcel data statewide (county assessor is the source) |
| Local stormwater / codes office | Pre-application meeting, buffer widths, grading-permit requirements — bring the survey, after the desk screen |

If a link moves, reach the same page from the agency's home site.
Do not guess a new URL.

## Desk screen — 30 minutes per parcel, in order

1. **Parcel viewer.** Owner, zoning, lot size, permit history.
   Turn on the floodplain / floodway layer. Note exactly where
   the flood zone sits: rear only, side, or whole lot.
2. **FEMA.** FIRM panel and FIRMette. Zone, panel number, BFE.
   Zone A (no BFE) is a flag — the flood track is harder.
3. **NHD / topo.** The blue line: reach name, flowline type,
   where it crosses the parcel.
4. **Street view and aerial.** Open channel, flowing water,
   defined bed and bank, wetland signature, or spring = stop.
   Grass lot with inlets, culvert, or headwall = keep going.
5. **Prior-determination viewer.** Record the outcome and date.
   Prior favorable finding = already cleared, price it as
   cleared. Prior stream finding = stop unless something
   material changed.
6. **Title / easement.** Read the document. Holder, width,
   what it allows, whether relocation or encroachment with
   written consent is possible. A GIS line without the document
   is unverified.
7. **Buildable-area test.** See below.
8. **End-buyer test.** Would the end buyer buy it even with a
   favorable field test? Record the buy-box price if one would.
   If none would, stop.
9. **Motivation test.** Owner signals (long-held, absentee /
   out-of-state, vacant, tax-delinquent, estate, expired or
   withdrawn listing, price cuts, long days on market, prior
   grading-permit denial or withdrawal). No motivation = nurture,
   not mail.

Record every step with the pull date. A screen without its date
is incomplete.

## Buildable-area test (in words, on the parcel record)

Sketch 1 — as mapped: lot minus easement, minus floodway, minus
setbacks, minus the buffer as mapped. How many end-buyer
footprints fit? If zero, the lot is dead as mapped — that is
expected for a candidate.

Sketch 2 — constraint removed: lot minus easement, minus
floodway, minus setbacks, with the buffer removed (or the
wetland boundary moved to the delineated line, or the flood
elevation corrected — whichever constraint the field test
targets). How many footprints fit? If the end-buyer product
fits in Sketch 2 and not in Sketch 1, the parcel is a candidate.
If it still fits nothing in Sketch 2, stop — the field test
does not save it.

Record both sketches in words on the record: which constraint
was removed in Sketch 2, what footprint size was tested, and
what setbacks were used. Do not present a word sketch as a
survey — the surveyor draws the real one.

## Challenge Score — blank worksheet

Copy this onto every parcel record. One point per line unless
stated. Total 0-10.

- [ ] Mapped constraint crosses the parcel, but no open channel
  / wetland is visible on aerial / street view — 2 points
- [ ] Pipe / culvert / inlet / headwall visible, or storm-drain
  infrastructure on or beside the lot — 2 points
- [ ] Easement / title document read (not just a GIS line) — 1
- [ ] Floodway / flood zone touches only part of the lot, with
  buildable ground outside it — 1
- [ ] Buildable-area test: 0 footprints with the constraint, the
  end-buyer product fits without it — 2
- [ ] No prior determination saying stream on this reach; or a
  prior determination already saying not-a-stream — 1
- [ ] Owner motivation stack (2+ signals, or a stale / expired /
  price-cut listing) — 1

Total: ___ / 10. Tier: 8-10 Tier 1; 5-7 Tier 2; 0-4 Tier 3.

Hard stops (score 0 regardless of points): open channel with
flowing water or fish visible; floodway covers the whole
buildable area; landlocked; no rezone path; conservation
easement; owner stated "no wholesalers" or "no assignments."

## Field-test brief template (one page per Tier 1 / Tier 2 parcel)

Copy, fill in, and hand to the operator — the skill does not send
it or hire anyone.

- Parcel: address / parcel ID, county, state, lot size, zoning.
- Constraint being tested: mapped feature, reach name, where it
  crosses the parcel, what source mapped it and when.
- State process: agency, test name and version, professional
  credential required, what decides it (threshold / finding).
- Reach: assess the full reach, upstream and downstream — one
  reach can be non-stream while the next downstream reach is a
  stream.
- Normal-weather window: precipitation for at least the prior
  three months (or the state's own window — record which).
- What to locate before layout: pothole / locate the pipe; do
  not assume the GIS centerline is the pipe centerline.
- Deliverable needed: written report, field data sheet, agency
  concurrence (or local acceptance) in writing, filed with the
  grading-permit set so a future reviewer does not re-apply the
  old mapped line.
- Floodplain handled separately: elevation certificate, no-rise
  if in floodway, flood vents / utilities above BFE where
  required. Finished floor elevation to be set by the civil
  engineer, not by this skill.

## Calibration

Re-fit quarterly against observed outcomes: parcels screened,
Tier 1 / 2 / 3 counts, field tests ordered, field-test outcomes,
closings. If Tier 1 parcels are not clearing at a materially
higher rate than Tier 2, the screen is wrong — say so and
re-fit. A weight that never predicts gets cut. Never judge the
screen on one batch or on one parcel.
