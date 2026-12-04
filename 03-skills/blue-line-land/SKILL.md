---
name: blue-line-land
description: Finds land parcels everyone passed on because a mapped constraint makes them look unbuildable — a blue line, an easement, a flood zone, a buffer, a wetland — and tests in the field whether that constraint is wrong on the ground, so a dead lot can become a deal. Works in any state or market the operator names. Given a state and county, it resolves that state's field-test process, screens parcels on free public maps, scores them, prices them on the downside case, and returns a ranked candidate packet with a field-test brief and draft outreach. It sends nothing, files nothing, and hires no one.
version: 1.0.0
---

## Location rule — read first

This skill is not limited to a fixed state, county, city, or market.

1. On first use, check the current project or deal record for its location: state or province, county or equivalent, municipality, parcel or project address, and jurisdiction.
2. If no location is recorded, ask the user for the location before doing location-specific work.
3. Use the location from the current project or deal for that work only. When the project or deal changes, confirm the new location instead of carrying the old one forward.
4. Verify current local law, ordinance, agency process, data source, fees, and benchmarks for that location from primary sources. Examples, directories, and prior-market notes in this skill are finding aids only, not limits and not proof for a new location.
5. Record the location, source, and date on every output. Mark anything that cannot be traced to a source as unverified.


# Blue-Line Land — Challenged-Constraint Parcels

## What this skill does

Given a state and a market, this skill finds land that the market has
written off because of a mapped constraint, and tests whether the map
is wrong on the ground. The pattern, from the Nashville case that
started it: a lot bought for a 2-house build for $300,000 looked
unbuildable — a 17-foot stormwater easement through the middle, a
FEMA floodway / Zone AE at the rear, and a stream buffer. A field
test proved the mapped "stream" was really a buried pipe. The
stream classification was removed, the buffer fell away, both houses
were built and sold in about 21 days. The easement, the pipe, and
the floodplain stayed — the houses were still designed around them.

That is the whole play: **a mapped constraint is a hypothesis, not
a verdict.** Verify it in the field, in normal weather, with the
right professional, before you pay for the land as if it is already
resolved — and before you walk away from it as if it is already lost.

It works for any AI with or without live data access:

- **With live data access** (browsing, county GIS, FEMA, state
  agency viewers): resolve the state's process, pull the parcels,
  run the desk screen, score them, and return the ranked packet.
- **Without live data access**: return the exact state-discovery
  worksheet, the desk-screen steps, the blank scoring worksheet,
  and the output packet format — so the operator can run the
  lookups and hand the results back for scoring.

## Approval gates

This skill prepares a packet only. It sends nothing, files nothing with an agency, hires no professional, and makes no offer. Outreach, field-test spending, and any offer require Human Owner approval under the package approval rules.

## The one honest rule

A field test has two possible answers. This skill ranks
**testability** — how likely the mapped constraint is to be wrong
on the ground, and how much deal is left if it is — never certainty
that it will be overturned. A high score means "worth paying for a
field test," never "will be reclassified." No copy, dossier, or
verdict in this skill may promise an outcome, a timeline from an
agency, or a buildable lot. Unverifiable fields are marked
**unverified**, never guessed. Nothing here is legal advice.

## Inputs

| Input | Example | Notes |
|---|---|---|
| State | TN, PA, NC, TX, OH | Required. Any state. Drives the state-discovery step — see `references/state-discovery.md`. Never assume one state's process applies in another. |
| County / market / city / zip | Davidson County, Nashville, 37210 | Best unit is the county — county records are the source. If only a state is given, pick the top 2-3 counties for infill land in that state (deal volume, entry price, free online records) and say which ones you picked and why. Never silently pick a county. |
| Property type | Vacant infill lot, teardown lot, small acreage | Default: vacant infill lot. Lot-size filter is set per market (Nashville case: a 2-house lot; 0.25 to 2 acres is the first-pass filter — adjust to the market and say so). |
| Constraint type | Blue line / mapped stream (default), floodway, wetland, buffer, easement | Default: mapped stream. One constraint type per run; a parcel can carry several, but each is tested separately — see Section 2. |
| End-buyer product | 2 houses, 1 house, duplex, small multi | Required for the buildable-area test. If unknown, test the smallest plausible product first (1 house) and say so. |
| Field-test budget | Operator-supplied, or blank | If blank, list the cost line items with no invented prices — get a quote per parcel. Never invent a QHP, survey, or engineering fee. |

## 1. The four layers — test each one separately

Every candidate parcel is a stack of separate layers. Removing one
does not automatically remove the others. Score each layer on its
own, and never price a parcel as if one win fixed the whole stack.

| Layer | What it is | Can a field test move it? |
|---|---|---|
| Mapped water feature | A blue line on the county parcel viewer, USGS topo, or National Hydrography Dataset suggesting a watercourse | Yes — by a state stream / hydrologic determination, if the field shows it is not a stream (see Section 3) |
| Recorded easement | A drainage, stormwater, utility, or access easement — a property right held by someone else | No, not by reclassification. Only by holder consent, relocation, or formal vacation after relocation. Read the easement document itself — a GIS line without the document is unverified |
| Floodplain / floodway | FEMA Zone A / AE and the regulatory floodway on the Flood Insurance Rate Map | No, not by a stream determination. Separate track: LOMA for natural ground above Base Flood Elevation, LOMR-F where fill raised the ground, full LOMR to redraw the map. A floodway challenge needs survey, hydrologic and hydraulic modeling, no-rise certification, local floodplain administrator sign-off, and FEMA review |
| Local buffer / setback | A water-quality buffer, riparian buffer, or setback in the local stormwater or zoning ordinance | Yes, if the underlying feature is reclassified — the buffer follows the feature. Buffer widths are local: verify them per jurisdiction, never carry one city's widths into another |
| Wetland (where present) | A mapped wetland or hydric-soil signature | Yes, by a formal wetland delineation (USACE manual + regional supplement) — a mapped wetland is not a delineated wetland until the field work says so |
| Zoning / access / utilities | Zoning that does not allow the product, landlocked access, no water / sewer | No field test fixes these. They need a variance, a rezone, an access easement, or a utility extension — price them as separate tracks, or treat them as hard stops |

## 2. Workflow

### Step 1. Resolve the state's process (before any parcel pull)

Run `references/state-discovery.md` for the named state. Answer
its eight questions from the state agency's own site, the local
ordinance, and the county GIS — do not guess, do not carry another
state's answers forward. Record the answer, the source, and the
date for each question. Any question left unverified is carried on
the parcel record as **unverified** and caps that parcel's verdict
at WATCH. The eight questions are: which agency decides stream vs.
non-stream; what professional does the field test and what
credential they need; what the test measures and what score or
finding decides it; how the agency concurs and how long it takes
(per the agency, not per this skill); whether the local government
accepts the state determination for buffer purposes; what the
local buffer widths are; who the local floodplain administrator is;
and where prior determinations are published so a parcel with an
existing determination can be found.

Worked examples are in `references/state-discovery.md` — Tennessee
(TDEC hydrologic determination, QHP, 19-point test), Pennsylvania
(PA DEP Chapter 105), and North Carolina (confirm before use).
Those are examples of how to resolve a state, not a list of states
this skill is limited to.

### Step 2. Build the candidate list

A parcel enters the screen only if all of the parcel-shape tests
are true:

- Vacant or teardown infill land in a residential zone that allows
  the end-buyer product (verify zoning per parcel — do not assume
  2 houses, a duplex, or any unit count).
- A mapped constraint crossing or touching the parcel: a blue line,
  a flood zone, a wetland signature, or an easement.
- A flood zone that touches part of the parcel, not the whole
  parcel — there must be buildable ground outside the floodway
  after setbacks.
- No open channel visible on aerial or street view for a stream
  candidate: grass lot, no defined bed and bank, no flowing water,
  no wetland signature. Pipe, culvert, inlet, headwall, or manhole
  visible is a positive signal, not a defect.

Stack owner motivation on top of the parcel shape, using the same
signals as any distressed-seller screen: long-held (10+ years),
absentee or out-of-state mailing address, vacant, tax-delinquent,
estate / deceased owner, expired or withdrawn listing, price cuts,
long days on market, prior grading-permit denial or withdrawal.
A candidate parcel with no motivation signal is a nurture record,
not a mail record. Check the state's prior-determination viewer
first: a prior finding that the feature is not a stream changes the
price — the lot is already cleared, do not pay for a new test
unless the reach or the project changed. A prior finding that it
is a stream is a stop unless something material changed.

### Step 3. Desk screen — 30 minutes per parcel, in order

Do the steps in order. A fail at any step stops the parcel — do
not spend the next step's time on it. Full detail and the source
stack are in `references/screening.md`.

1. **County parcel viewer.** Owner, zoning, lot size, permit
   history. Turn on the floodplain / floodway layer.
2. **FEMA Flood Map Service Center.** FIRM panel, zone, Base
   Flood Elevation, floodway hatching. Save the FIRMette with
   the file. No BFE (Zone A) is a flag — the flood track is
   harder and the build elevation is not published.
3. **National Hydrography Dataset / USGS topo.** The blue line
   itself — reach, flowline type, whether it crosses the middle,
   the edge, or only a corner. A line modeled from topography
   is not an observed channel.
4. **Street view and aerial.** Look for an open channel. Flowing
   water, a defined bed and bank, a wetland signature, or a
   spring is a stop — that is a stream until the field test says
   otherwise. A grass lot with inlets, a culvert, or a headwall
   keeps going.
5. **Prior-determination viewer.** Record any prior finding on
   this reach and its date.
6. **Title / easement document.** Holder, width, what it allows,
   whether relocation or encroachment with written consent is
   even possible.
7. **Buildable-area test.** Sketch the lot minus easement, minus
   floodway, minus setbacks, minus the buffer as mapped. Then
   sketch it again with the buffer removed. If the first sketch
   fits nothing and the second fits the end-buyer product, the
   parcel is a candidate. If the second sketch still fits
   nothing, stop — the field test does not save it.
8. **End-buyer test.** Would the end buyer buy it even with a
   favorable field test? If no buyer would, stop. Record the
   buy-box price if one would.
9. **Motivation test.** Score the owner signals. No motivation
   means nurture, not mail.

Record every step on the parcel record with the pull date. A
screen without its date is incomplete.

### Step 4. Score it — the Challenge Score (0-10)

| Check | Points |
|---|---|
| Mapped constraint crosses the parcel, but no open channel / wetland is visible on aerial / street view | 2 |
| Pipe / culvert / inlet / headwall visible, or storm-drain infrastructure on or beside the lot | 2 |
| Easement / title document read (not just a GIS line) | 1 |
| Floodway / flood zone touches only part of the lot, with buildable ground outside it | 1 |
| Buildable-area test: 0 footprints with the constraint, the end-buyer product fits without it | 2 |
| No prior determination saying stream on this reach; or a prior determination already saying not-a-stream | 1 |
| Owner motivation stack (2+ signals, or a stale / expired / price-cut listing) | 1 |

**Tiers:** 8-10 Tier 1 — field-test brief first, then outreach.
5-7 Tier 2 — outreach in parallel with the field-test brief.
0-4 Tier 3 — nurture only; re-screen if the listing, the permit
history, or the prior-determination map changes.

**Hard stops (score 0 regardless of points):** open channel with
flowing water or fish visible; floodway covers the whole buildable
area; lot is landlocked; no rezone path; conservation easement;
owner has stated "no wholesalers" or "no assignments."

### Step 5. Price it — supplied-model price on the downside case

**Recommended price and terms come only from the company underwriting model supplied by the Human Owner. This skill provides no pricing formula.
costs - holding costs - required margin.**

Price all three cases and offer on the downside case — see
`references/pricing.md`:

- **Downside (field test says stream / constraint stays):** smaller
  product, smaller footprint, or no build. Price the lot as if the
  constraint stays. If there is no deal at that price, do not pay
  the upside price and hope.
- **Base (field test says not-a-stream):** the end-buyer product
  as planned, easement and floodway respected, finished floor
  above BFE, pipe located and protected.
- **Costs to carry in every case:** field-test professional and
  report, civil engineering and grading design, ALTA / boundary
  survey showing every easement, title for the easement document,
  potholing / pipe location, pre-application meeting, grading-
  permit fees, elevation certificate, and a contingency for pipe
  damage. The Nashville pipe strike produced a $67,366.68 invoice
  (September 10, 2024, Project Resources Group, 1511 Ann Street),
  covered by the subcontractor's insurance — budget the risk, do
  not assume insurance covers the next one, and do not put
  footings, retaining walls, or heavy fill over a pipe without
  written approval from the easement holder.

If the field test says stream, the fallback is not "give up." It
is a variance / buffer encroachment request with mitigation, a
redesigned footprint, or a decision to walk away. Walking away is
a valid outcome — record it and move on.

### Step 6. Write the field-test brief

For each Tier 1 and Tier 2 parcel, write a one-page brief for the
professional who will do the field work — see
`references/screening.md` for the template. Name the professional
by role, not by firm: the stream professional does the
determination, the civil engineer designs grading and stormwater,
the surveyor locates the pipe and the easement. State the reach
(upstream and downstream — one reach can be non-stream while the
next downstream reach is a stream), the normal-weather window,
and what evidence is needed. The skill does not hire anyone; the
brief is ready for the operator to send.

### Step 7. Draft the outreach (do not send it)

Draft from `references/copy-angles.md`: the landowner touches and
the end-buyer disposition note. Every touch is a draft. No touch
may promise a field-test outcome, a timeline, or a buildable lot.
State the determination status honestly on every Deal Sheet:
"determination pending — no field test yet," "favorable — [finding],
agency concurrence [date / pending]," or "stream — constraint stays."
Redact the exact property address until the buyer confirms intent.

### Step 8. Output the packet

- Ranked candidate list with Challenge Score, tier, pull date,
  and the one-line reason each parcel passed or failed.
- One dossier per Tier 1 and Tier 2 parcel: desk-screen fields,
  FIRMette reference, easement holder and terms, buildable-area
  test (both sketches, in words), downside and base cases from the supplied underwriting model, field-test
  brief, and draft outreach.
- Kill list: every parcel that failed, with the step that killed
  it — so the same parcel is not re-screened blind next month.
- Measurement sheet: parcels screened, Tier 1 / 2 / 3 counts,
  field tests ordered, field-test outcomes, closings. Re-fit the
  screen quarterly against observed outcomes — which scored
  parcels reached a field visit, which cleared, which closed. A
  screen weight that never predicts gets cut.

## Standing rules (do not break these)

- **Any state, any market the operator names.** Never carry one
  state's process, buffer widths, or timelines into another state.
  An unverified state answer caps the parcel at WATCH.
- **No invented data, numbers, fees, deal counts, or guarantees.**
  Scores are probabilities, never promises. Every claim traces to
  something true about the parcel or the source that said it.
- **No legal advice.** This skill finds parcels and frames the
  field test. The determination, the permit, and the easement call
  belong to the qualified professional, the agency, and the
  easement holder.
- **The map is not the ground.** A blue line, a flood zone, and a
  GIS easement line are screening tools. The field test, the
  survey, and the recorded document decide.
- **Outputs are plain text and tables only.** No decorative glyphs,
  shapes, symbols, or hidden marks in anything produced.

## References beside this file

- `references/state-discovery.md` — the eight-question worksheet
  for any new state, with worked examples (Tennessee, Pennsylvania,
  North Carolina) and the federal tracks (USACE jurisdictional
  determination, FEMA LOMA / LOMR-F / LOMR).
- `references/screening.md` — the desk screen in full, the source
  stack, the buildable-area test, the field-test brief template,
  and the blank scoring worksheet.
- `references/pricing.md` — downside / base pricing, the cost
  stack, fallbacks, and the Nashville pipe-damage risk.
- `references/copy-angles.md` — landowner touches, the disposition
  note, and the never-say list.
- `blue-line-land-prompt.md` — standalone pasteable prompt for
  any AI, no files needed.
