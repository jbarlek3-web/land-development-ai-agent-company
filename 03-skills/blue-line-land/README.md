# Blue-Line Land — Skill Package

A portable skill for finding land parcels everyone passed on
because a mapped constraint makes them look unbuildable — a blue
line, an easement, a flood zone, a buffer, a wetland — and testing
whether that constraint is wrong on the ground, so a dead lot can
become a deal. Works in any state or market the operator names.

Built November 30, 2026 from the Nashville field-correction case:
$300,000 land for a 2-house build, 17-foot stormwater easement,
FEMA floodway / Zone AE at the rear, QHP Secondary Field
Evaluation score 14 (under 19 = wet weather conveyance, not a
stream, under TDEC's test), both houses built and sold in about
21 days. Reel-reported, not independently verified.

## No gates

This skill has no gates. Do not stop for a buyer gate, a
compliance validation, a market-entry approval, or a copy
approval in order to run it. The operator clears those before
invoking the skill; by the time it is used, the market is already
chosen and the gate is already cleared. The skill sends nothing,
files nothing, and hires no one — it returns a packet the
operator acts on.

## Files

| File | What it is |
|---|---|
| `SKILL.md` | The skill itself — self-contained; load this and go |
| `blue-line-land-prompt.md` | Standalone pasteable prompt for any AI (ChatGPT, Claude, Gemini, Grok) — no files needed |
| `references/state-discovery.md` | Eight-question worksheet for any new state, with worked examples (Tennessee, Pennsylvania, North Carolina) and the federal tracks |
| `references/screening.md` | Desk screen in full, source stack, buildable-area test, field-test brief template, blank scoring worksheet |
| `references/pricing.md` | Downside / base pricing, cost stack, fallbacks, Nashville pipe-damage risk |
| `references/copy-angles.md` | Landowner touches, disposition note, never-say list |

## What it does

- Resolves the named state's field-test process before any
  parcel pull — agency, professional, test, concurrence, local
  buffer widths, floodplain administrator, prior-determination
  viewer. Never carries one state's process into another.
- Screens parcels on free public maps in a fixed 30-minute
  order: parcel viewer, FEMA, NHD / topo, street view, prior
  determinations, title / easement document, buildable-area
  test, end-buyer test, motivation test.
- Scores each parcel 0-10 (Challenge Score) and tiers it:
  8-10 Tier 1, 5-7 Tier 2, 0-4 nurture only, with hard stops.
- Prices only from the company underwriting model supplied by the Human Owner, checked on the downside case.
  exit execution cost - closing costs - holding costs - required
  margin. Offers on the price that works if the field test
  says the constraint stays.
- Returns a ranked packet with a one-page field-test brief per
  Tier 1 / Tier 2 parcel and draft outreach that promises
  nothing about the outcome.
