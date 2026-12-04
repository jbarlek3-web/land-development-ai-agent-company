# Signal Definitions — Pre-Listing Land Seller ID

Seven distress/motivation signals are scored per parcel. Signals stack: the more that fire
simultaneously, the higher the probability of seller motivation.

## Scoring Rules

| Signal | Points | Logic |
|--------|--------|-------|
| `out_of_state_owner` | +1 | `mail_state` ≠ property state |
| `absentee_owner` | +1 | First 10 chars of mailing address ≠ site address |
| `long_ownership_Nyr` | +1 or +2 | Deed/sale date ≥ 10 yrs ago (+1); ≥ 20 yrs ago (+2) |
| `vacant_land` | +1 | `class_desc` or `prop_desc` contains VACANT or UNIMPROVED |
| `low_value_per_acre_$N` | +1 | `assessed_value / acres < $1,000` |
| `multiple_owners` | +1 | `owner2` field is non-empty |
| `estate_or_trust` | +1 | `owner1` contains: ESTATE, HEIRS, TRUSTEE, TRUST, ET AL, ET UX, EXECUTOR |

Maximum possible score: 8 (long_ownership ≥20yr scores 2)

## Tier Assignment

| Tier | Score | Recommended Action |
|------|-------|--------------------|
| 1 | ≥ 3 | Immediate outreach — highest motivation probability |
| 2 | 2 | 60-day direct mail campaign |
| 3 | 1 | Quarterly nurture sequence |
| 4 | 0 | Awareness only — monitor for signal changes |

## Signal Interpretation Notes

**out_of_state_owner + absentee_owner together**: Owner does not live in the state AND
does not live at the property. Strong indicator of inherited or investment land with low
emotional attachment.

**estate_or_trust + multiple_owners**: Inherited land held by heirs or trustees. Probate
and estate situations frequently lead to motivated sales due to carrying costs, disagreements
among heirs, and desire to liquidate.

**long_ownership + low_value_per_acre**: Land held for 10+ years that has not appreciated
suggests the owner is not actively managing or developing it — classic "forgotten land"
pattern.

**vacant_land + low_value_per_acre**: Unimproved land with low assessed value indicates
no active use. Owner may be paying taxes on an asset they derive no income from.

## Acreage Filter Rationale

Default range: **5–100 acres**

- Below 5 acres: Too small for most land investment strategies; high noise
- Above 100 acres: Institutional-scale; different buyer pool and negotiation dynamics
- Adjust `--min-acres` and `--max-acres` in `fetch_parcels.py` for different strategies
