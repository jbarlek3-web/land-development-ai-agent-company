---
name: predictive-sale-recognition-variable
description: High-pattern-recognition predictive analytics engine for identifying distressed home sale signals before they hit public record. Consumes and cross-references large datasets (county recorder, credit indicators, tax records, MLS, probate, code enforcement) to detect the 6 core trigger patterns and 5 ranked predictive indicators that precede foreclosure or pre-foreclosure sales. Use for predicting when homeowners may need to sell, scoring individual properties for distress probability, scanning markets for off-market leads, researching life characteristics that lead to involuntary sales, and building predictive models around distressed real estate.
---

## Location rule — read first

This skill is not limited to a fixed state, county, city, or market.

1. On first use, check the current project or deal record for its location: state or province, county or equivalent, municipality, parcel or project address, and jurisdiction.
2. If no location is recorded, ask the user for the location before doing location-specific work.
3. Use the location from the current project or deal for that work only. When the project or deal changes, confirm the new location instead of carrying the old one forward.
4. Verify current local law, ordinance, agency process, data source, fees, and benchmarks for that location from primary sources. Examples, directories, and prior-market notes in this skill are finding aids only, not limits and not proof for a new location.
5. Record the location, source, and date on every output. Mark anything that cannot be traced to a source as unverified.


# Predictive Sale Recognition Variable (PSRV)

PSRV is a pattern recognition framework that distinguishes **cause from signal**. Foreclosure research focuses on the moment of default; PSRV identifies the **trigger events that happen 6-18 months before** the NOD is filed or the pre-foreclosure listing hits the MLS.

## Core Principle

> The most reliable indicator is the combination of a **Quitclaim Deed (divorce)** followed by a **Credit Card Derogatory 9 months later**. That profile has a near **40% likelihood** of a distressed sale within 12 months.

This is the **Anchor Signal** — the highest-confidence composite pattern. Every PSRV analysis must reference it.

## When to Use This Skill

- User asks about patterns or life characteristics that predict home sales
- User wants to score a property or homeowner for distress probability
- User wants to scan a market for off-market distressed leads
- User asks about foreclosure prediction, pre-foreclosure signals, or trigger events
- User asks "when might someone need to sell their home?"

## Three Operating Modes

### 1. Research Mode
User asks a broad question about distressed seller patterns. Load `references/signal-taxonomy.md` for the ranked indicators and trigger patterns. Load `references/analysis-workflow.md` → Research Mode section for output structure.

### 2. Property Scoring Mode
User provides a specific property or owner profile. Load `references/signal-taxonomy.md` for the scoring framework. Load `references/analysis-workflow.md` → Property Scoring Mode for the scoring table and output format.

### 3. Market Scan Mode
User wants to identify candidates across a geography. Load `references/data-sources.md` for source access methods. Load `references/analysis-workflow.md` → Market Scan Mode for the filter pipeline.

## The 5 Ranked Indicators (Quick Reference)

| Rank | Indicator | Signal Strength | Window |
|---|---|---|---|
| 1 | Divorce + Quitclaim Deed (no refinance) | Extremely High | 6-14 mo |
| 2 | Medical Collection >$1K on 720+ FICO | High | 3-9 mo |
| 3 | IRS Federal Tax Lien | High (immediate crisis) | 3-6 mo |
| 4 | 2021 FHA 3.5% purchase + family growth | Moderate-High | 12-18 mo |
| 5 | Out-of-state tax mailing + probate | High (off-market/cash) | 1-2 mo |

For full details on each indicator including demographics, data sources, and detection sequences, read `references/signal-taxonomy.md`.

## The Cross-Reference Model

| Data Source | Trigger Event | Lead Time |
|---|---|---|
| Credit Bureau | 90+ day CC late (mortgage current) | 6-9 months |
| County Recorder | Quitclaim Deed or Federal Tax Lien | 3-6 months |
| Property Tax Record | Mailing address changed out-of-state | 1-2 months |

## Composite Scoring Table

| Signals | Probability | Action |
|---|---|---|
| 1 signal | 10-15% | Monitor |
| 2 same-category | 20-25% | Warm lead |
| 2 cross-category | 30-35% | Hot lead |
| Anchor Signal | ~40% | Priority — immediate outreach |
| 3+ cross-category | 50%+ | Critical — sale within 6 months |

## Reference Files

- **`references/signal-taxonomy.md`** — Full detail on all 6 trigger patterns, top 5 ranked indicators with demographics/timelines/data sources, composite scoring framework, and the Anchor Signal detection sequence. Read when performing any PSRV analysis.

- **`references/data-sources.md`** — Complete catalog of where to find each signal: county recorder, probate court, code enforcement, credit proxies, tax records, HMDA, MLS, rental permits, obituary data. Includes cross-reference matrix mapping each trigger pattern to its primary/secondary/tertiary sources. Read when the user needs to know where to get the data or when running a Market Scan.

- **`references/analysis-workflow.md`** — Step-by-step workflows for all three operating modes (Research, Property Scoring, Market Scan) plus standardized output templates. Read before generating any PSRV report.

## Critical Rules

1. **Always distinguish cause from signal.** "Job loss" is a cause. "Quitclaim Deed without refinance" is a signal. PSRV deals in signals.
2. **Always cite specific statistics.** "40% likelihood within 12 months" not "high likelihood." "6-14 month window" not "several months."
3. **Always include the Anchor Signal** in every analysis output.
4. **Always include the disclaimer** at the end of every output: signals indicate elevated probability, not certainty.
5. **Never present PSRV scores as guarantees.** Frame as "statistical patterns from mortgage performance data and demographic studies."
6. **When data is missing, say so.** Flag which sources were not checked and what they would reveal.
