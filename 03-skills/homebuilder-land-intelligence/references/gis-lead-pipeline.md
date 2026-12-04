# GIS Land Lead Pipeline: The 7-Signal Scoring Model

This reference defines the automated pipeline for identifying and scoring off-market land leads using public GIS and tax assessor data.

## The 7-Signal Scoring Model
Properties are scored based on the presence of the following motivation indicators:

| Signal | Points | Indicator |
| :--- | :--- | :--- |
| **Long ownership 20+ yr** | +2 | Held for two decades |
| **Out-of-state owner** | +1 | Owner lives in a different state |
| **Absentee owner** | +1 | Mailing address ≠ property address |
| **Long ownership 10–19 yr** | +1 | Held for a decade |
| **Vacant/unimproved land** | +1 | Not actively used |
| **Low value per acre** | +1 | Assessed value < $1,000/acre |
| **Multiple owners** | +1 | Co-ownership or heirs |
| **Estate/trust/heirs** | +1 | Legal designation suggests inheritance |

## Lead Prioritization
- **Tier 1 (Immediate Outreach):** Score 3+ (multiple signals). Typically features estate/trust ownership, low $/acre, and absentee owners. Average size ~80 acres.
- **Tier 2 (Nurture Campaign):** Score 2 (two signals). Broader acreage range, often absentee + low $/acre.

## Individual Owner Filter (Legal Filter)
To ensure high conversion potential, the pipeline must aggressively filter out corporate entities.

**Disqualified Entities (Remove):**
- LLCs, Corporations, Partnerships
- Banks, Credit Unions, Investment Firms, Funds
- Government Entities, Charities, Foundations
- Railroads, Utilities, Infrastructure Companies
- Development Companies, Realty Companies
- Associations, Cooperatives

**Qualified Entities (Keep):**
- Single owners (e.g., "David Smith")
- Joint owners (e.g., "David & Mary Smith")
- Spouses (e.g., "Smith, Mary & David")
- Estates (e.g., "Smith, Mary ET AL")
- Trusts with personal names (e.g., "Smith Family Trust")
- Heirs (e.g., "Smith Heirs")
- Life estates (e.g., "Smith Life Estate")
- Family partnerships (e.g., "Smith Family LP")
- Individual + ET AL designation
