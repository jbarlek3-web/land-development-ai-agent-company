# Analysis Workflow — Predictive Sale Recognition Variable

## Table of Contents
1. [Research Mode](#research-mode)
2. [Property Scoring Mode](#property-scoring-mode)
3. [Market Scan Mode](#market-scan-mode)
4. [Output Format](#output-format)

---

## Research Mode

Use when the user asks a broad research question about distressed seller patterns, foreclosure prediction, or life event triggers. Example: "Research patterns that predict when someone might need to sell their home."

### Workflow

1. **Identify the research scope** — Is the user asking about a specific trigger (divorce, medical, tax lien), a specific market (Sunbelt, rural), or all patterns generally?
2. **Load signal-taxonomy.md** — Pull the relevant trigger patterns and ranked indicators.
3. **Cite specific data points** — Use the statistics, percentages, and timelines from the taxonomy. Do not generalize. State "40% likelihood within 12 months" not "high likelihood."
4. **Distinguish cause from signal** — The user wants observable, actionable signals (Quitclaim Deed filing, credit utilization spike), not abstract causes (job loss, bad economy).
5. **Structure the output** around the predictive model framework: Data Source → Trigger Event → Lead Time to Sale.
6. **Always include the Anchor Signal** — Quitclaim Deed + Credit Card Derogatory 9 months later = ~40% distressed sale within 12 months.

---

## Property Scoring Mode

Use when the user provides a specific property or homeowner profile and asks for a distress likelihood assessment.

### Workflow

1. **Collect available data points** — What do we know? Owner name, property address, deed history, tax status, mailing address, any public records.
2. **Map data to signal taxonomy** — For each known data point, check if it matches a trigger pattern from signal-taxonomy.md.
3. **Count and categorize signals:**

| Signals Found | Category Match | Score |
|---|---|---|
| 0 signals | — | No distress indicators detected |
| 1 signal | Single category | 10-15% — Monitor (watch list) |
| 2 signals | Same category | 20-25% — Warm lead |
| 2 signals | Different categories | 30-35% — Hot lead |
| Anchor Signal present | Quitclaim + CC Derog | ~40% — Priority lead |
| 3+ signals | Multiple categories | 50%+ — Critical |

4. **Estimate timeline** — Use the prediction window from the matching trigger pattern(s). When multiple patterns overlap, use the shortest window.
5. **Recommend action** — Based on score: Monitor, Research Deeper, Initiate Outreach, or Immediate Outreach.
6. **Flag missing data** — Explicitly state which data sources were not available and what they would reveal if checked.

---

## Market Scan Mode

Use when the user wants to identify distressed sale candidates across a geographic area or dataset.

### Workflow

1. **Define the scan parameters** — Geography (county, ZIP, city), property type, time range.
2. **Prioritize data sources by availability:**
   - County Recorder (Quitclaim Deeds, Tax Liens) — most accessible
   - Property Tax Records (mailing address mismatches, delinquencies) — second most accessible
   - MLS data (distress keywords, high DOM) — requires agent access
   - Probate/Obituary cross-reference — labor intensive but high signal
3. **Apply filters in priority order:**
   - First pass: Quitclaim Deeds filed in last 6 months (divorce transfers)
   - Second pass: Federal Tax Liens filed in last 12 months
   - Third pass: Tax mailing address changed to out-of-state in last 6 months
   - Fourth pass: Properties with code enforcement violations + absentee owner
4. **Score each result** using the Property Scoring Mode framework.
5. **Rank output** by distress probability (highest first), then by estimated timeline (shortest first).

---

## Output Format

All PSRV analysis outputs follow this structure:

### For Research Questions
```
## Predictive Sale Recognition Variable — [Topic]

### Key Findings
[2-3 sentence executive summary with the strongest statistical claim]

### Trigger Patterns Identified
[Ranked list of relevant patterns with signal strength, prediction window, and data source]

### The Predictive Model
[Cross-reference table: Data Source → Trigger Event → Lead Time]

### The Anchor Signal
[Always include: Quitclaim + CC Derog = 40% within 12 months]

### Recommended Data Sources
[Specific sources to monitor for these signals]

### Disclaimer
This analysis identifies statistical patterns from mortgage performance data and demographic studies. Individual outcomes vary. Signals indicate elevated probability, not certainty. Always verify through direct property research before taking action.
```

### For Property Scoring
```
## PSRV Score — [Property Address]

### Distress Probability: [X%] — [Monitor/Warm/Hot/Priority/Critical]

### Signals Detected
[Table: Signal | Source | Date | Pattern Match]

### Estimated Timeline
[X months to probable listing/sale based on pattern windows]

### Missing Data
[What we don't know and where to find it]

### Recommended Action
[Specific next step based on score tier]

### Disclaimer
[Same as above]
```

### For Market Scans
```
## PSRV Market Scan — [Geography]

### Scan Parameters
[Area, date range, sources checked]

### Results Summary
[X properties flagged, Y priority leads, Z critical leads]

### Priority Leads (Ranked)
[Table: Address | Score | Primary Signal | Est. Timeline | Recommended Action]

### Disclaimer
[Same as above]
```
