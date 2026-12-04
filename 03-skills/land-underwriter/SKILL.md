---
name: land-underwriter
description: "Underwrite a land parcel for the current project location using the company-supplied buy criteria and underwriting model, with sourced inputs, downside case, and a pursue, hold, or pass recommendation. Adapted from a stored land-underwriting skill with fixed formulas and benchmarks removed."
---

# Land Underwriter

## Location rule — read first

This skill is not limited to a fixed state, county, city, or market. On first use, check the current project or deal record for its location. If no location is recorded, ask the user for the location before doing location-specific work. Use that location for the current project or deal only, verify current local law, agency process, data sources, and benchmarks from primary sources, and record location, source, and date on every output.

## Inputs needed before starting

- Project or deal location and parcel identifier, confirmed under the location rule above.
- Company buy criteria and underwriting model supplied by the Human Owner, with version and date. This skill provides no pricing formula, margin, fee, cap rate, cost benchmark, or return target.
- Approved comp, cost, utility, zoning, flood, environmental, and market sources for that location.

## Workflow

1. Verify parcel identity, acreage basis, ownership of record, zoning indication, access, utilities, flood and environmental flags, and entitlement path from primary or authorized sources for the location.
2. Build yield or product scenarios only from the supplied criteria and documented local requirements. Label preliminary yield as preliminary.
3. Select comparable sales under the supplied model rules. Separate sold, pending, and listed evidence. Never present a list price or automated estimate as a sold price.
4. Run the supplied underwriting model exactly as provided. Show every input, source, date, assumption, and unknown. If an input cannot be traced, mark it unverified and show the effect on the recommendation.
5. Show a downside case, base case, and the conditions that would change the recommendation.
6. Compare the result line by line with the supplied buy criteria and recommend pursue, hold, or pass, with recommended price and terms for Human Owner approval.

## Outputs

- Underwriting memo with location, parcel, model version, inputs, sources, dates, assumptions, unknowns, risks, scenarios, and recommendation.
- Evidence register and open-items list.

## Human approval

Human Owner approval is required before any offer, price, terms, contract, earnest money, or closing step. This skill does not approve a deal and does not give legal, tax, engineering, or financial advice.
