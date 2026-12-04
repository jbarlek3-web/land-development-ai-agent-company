# Parcel Report Format

Exact formatting for single-parcel reports and the six batch deliverables referenced in Step 6 of
SKILL.md.

---

## Single-Parcel Report

Use this exact structure when analyzing one parcel in depth.

```
# Failed Subdivision Parcel Acquisition Report

## Parcel Snapshot
- APN:
- State:
- County:
- Subdivision:
- Acreage:
- Status:
- List price:
- Term price:
- Taxes:
- POA:
- Road access:
- Electric:
- Water:
- Sewer/septic:
- Mobile-home rules:
- RV rules:
- Flood zone:
- Terrain:
- Listing channels:

## Failure Diagnosis
- Primary failure type:
- Secondary failure type:
- Recoverable or structural?
- Why the parcel likely failed:

## Scorecard
| Category | Score |
|---|---|
| Recoverability of failure | X/20 |
| Legal access and physical usability | X/20 |
| Utility and use legality | X/20 |
| Price-to-exit spread | X/15 |
| Market demand and buyer pool | X/10 |
| Disposition channel fit | X/5 |
| Operational drag | X/5 |
| Strategic fit for Elegment | X/5 |
| **Total** | **X/100** |

## Acquisition Verdict
[Pursue aggressively / Pursue with diligence / Option only / Low offer only / Watch / Pass / Hard pass]

## Exit Strategy
[Cash resale / Owner-finance resale / MLS retail / Neighbor sale / Bundle / Assignment / Liquidation / Do not acquire]

## Value-Creation Path
- What can be fixed:
- What cannot be fixed:
- Best buyer avatar:
- Best marketing angle:
- Best sales channel:
- Target resale price:
- Target term price:
- Target down payment:
- Target monthly payment:
- Maximum allowable offer:
- Required due diligence before contract:
- Required due diligence before closing:

## Fatal Flaws
[List only true deal-killers or major profit killers — omit if none]

## Final Action
[Pursue now / Negotiate to target basis / Option only / Bundle first / Assign only / Watch / Pass / Hard pass]
```

---

## Batch Deliverable 1: Portfolio Summary

```
## Portfolio Summary
- Total parcels analyzed:
- Count by state: [table]
- Count by county: [table]
- Count by subdivision: [table]
- Count by status: [table]
- Total acreage:
- Median acreage:
- Total listed value:
- Count by failure type: [table — all 13 types]
- Count by recommended action: [table — Pursue / Pursue w/ Diligence / Option / Watch / Pass / Hard Pass]

### Top 10 Pursuit Candidates
### Top 10 Pass Candidates
### Top 10 Bundle Candidates
### Top 10 Owner-Finance Candidates
### Top 10 Liquidation Candidates
```

Each "Top 10" list should be a compact table: APN, location, score, one-line reason.

---

## Batch Deliverable 2: Parcel-Level Table

One row per parcel, every parcel in the dataset:

| APN | County | State | Acres | Status | Failure Type | Score | Action | Exit Route | Max Offer | Key Risk |
|---|---|---|---|---|---|---|---|---|---|---|

---

## Batch Deliverable 3: Priority Pursuit List

For each parcel scored 70+ (Pursue Aggressively or Pursue With Diligence):

```
### [APN] — [State, County, Subdivision]
- Acreage:
- Current price:
- Estimated resale price:
- Estimated term price:
- Target acquisition price:
- Required due diligence:
- Best buyer avatar:
- Best listing channel:
- Reason to pursue:
```

---

## Batch Deliverable 4: Pass List

For each parcel scored below 55, or any hard-gated parcel:

```
### [APN]
- Reason for pass:
- Fatal flaw:
- Could this become viable later? [Yes/No + condition]
- Trigger that would change the decision:
```

Keep these terse — one short paragraph max per parcel. The point is a fast scan, not a full
write-up.

---

## Batch Deliverable 5: Bundle Candidate List

Group parcels that should be evaluated together, not separately:

```
### Bundle: [Subdivision name / area]
- APNs included:
- Same subdivision confirmed? [Yes/No]
- Contiguity status: [contiguous / near / scattered]
- Combined acreage:
- Combined taxes:
- Combined POA fees:
- Bundle list price (sum of individual):
- Individual exit value vs. bundle exit value:
- Buyer story for the bundle:
```

---

## Batch Deliverable 6: Acquisition Feedback

Narrative section, not a table — write this as direct guidance to the acquisitions team:

```
## Acquisition Feedback

**Pursue more of:** [failure types / parcel profiles that performed well in this batch]

**Stop buying:** [failure types / parcel profiles that consistently failed structural gates]

**Counties/subdivisions to source more from:**

**Counties/subdivisions to avoid:**

**Data fields causing the most underwriting friction:** [what's most often missing and why it matters]

**Exit routes producing the strongest opportunities in this batch:**
```

This section is meant to improve the *next* sourcing batch, not just summarize this one — be
specific enough that a sourcing team could act on it directly.
