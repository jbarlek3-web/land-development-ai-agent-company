# Signal Taxonomy — Predictive Sale Recognition Variable

## Table of Contents
1. [Top 5 Predictive Indicators (Ranked)](#top-5-predictive-indicators)
2. [The 6 Core Trigger Patterns](#the-6-core-trigger-patterns)
3. [Composite Signal Scoring](#composite-signal-scoring)
4. [The Anchor Signal](#the-anchor-signal)

---

## Top 5 Predictive Indicators

Ranked by lead time and accuracy. Use this hierarchy when scoring a property or homeowner profile.

### Rank 1: Divorce + Quitclaim Deed (Without Refinance)

**Why #1:** Most deterministic trigger. When one spouse signs over the house via Quitclaim Deed but the mortgage remains in both names, the departing spouse remains legally liable. The remaining spouse must refinance to remove that liability. At current rates (~6.5-7%), 70% fail the DTI qualification for a new loan.

| Attribute | Value |
|---|---|
| Signal Strength | Extremely High |
| Prediction Window | 6-14 months |
| Data Source | County Recorder — Quitclaim Deed without corresponding refinance payoff |
| Key Indicator | Lis Pendens (divorce) followed by Quitclaim Deed, no new mortgage recorded within 90 days |

**Timeline:** Home is usually fine for first 6 months while marital estate pays bills. Distress hits when remaining spouse realizes they cannot refinance to remove departing spouse's name.

### Rank 2: Medical Collection >$1,000 on 720+ FICO Profile

**Why #2:** The "Crisis of the Middle Class" indicator. Pristine mortgage payment history but bleeding cash. They want to sell before the mortgage goes late to protect equity and credit. Most motivated sellers but hide distress from neighbors.

| Attribute | Value |
|---|---|
| Signal Strength | High |
| Prediction Window | 3-9 months |
| Data Source | Credit Bureau — Medical Collection record on a 720+ FICO with revolving utilization spike from <30% to >80% in one quarter |
| Key Demographic | Homeowners aged 55-65 with significant equity but fixed income/illiquid assets |

**The "Cancer/Widow" Effect:** Homeowner can pay the mortgage or the medical co-pays. They choose medical care for 6-9 months before missing the first house payment. Prime candidates for pre-foreclosure sale because they have equity to protect.

### Rank 3: IRS Federal Tax Lien Filing

**Why #3:** IRS has super-priority lien rights. Bank cannot foreclose without paying IRS first (or getting a discharge). Homeowner cannot refinance, cannot get HELOC, cannot get reverse mortgage. Only way to clear the lien and avoid bank account levy is sale of the home.

| Attribute | Value |
|---|---|
| Signal Strength | High (Immediate Liquidity Crisis) |
| Prediction Window | 3-6 months |
| Data Source | Public Records — Notice of Federal Tax Lien |
| Key Demographic | Self-employed (1099 income) — plumbers, contractors, real estate agents who had a great 2021, spent the cash, owe $40k+ in back taxes for 2022/2023 |

**Timeline:** Homeowner can usually make 3-6 more mortgage payments before IRS levy on bank accounts forces the sale. They often call an agent first asking "How fast can we close?"

### Rank 4: 2021 Purchase + FHA 3.5% Down + Second Child Born 2025

**Why #4:** Spatial constraint trigger. Bought 1,400 sq ft starter home in 2021 at 3% interest. Now two kids, need 4 bedrooms. Selling means losing 3% rate for 7% rate and home is worth less than purchase price.

| Attribute | Value |
|---|---|
| Signal Strength | Moderate-High |
| Prediction Window | 12-18 months (via rental permit data first) |
| Data Source | Loan origination data (FHA, 2020-2021 vintage) + birth records or census demographic shifts |
| Key Markets | Sunbelt — Austin, Phoenix, Boise where Zillow HVI is 10%+ below 2021 purchase price |

**The "Accidental Landlord" Pipeline:** They list the house for rent first. When the tenant stops paying or damages the property, they list for sale in a panic 12 months later. Look for rental permit applications as the early warning.

**Behavioral Pattern:** Will list 3-4 months before first missed payment. Trying to avoid credit ruin. If it doesn't sell at a price that clears the lien, transitions to Short Sale listing.

### Rank 5: Out-of-State Tax Bill Mailing Address + Probate Filing

**Why #5:** Property has become a liability to the heir. Cannot afford maintenance, property taxes in escrow have run out, house is deteriorating. The moment the city issues a mowing citation, the heir calls an agent to sell "as-is, fast."

| Attribute | Value |
|---|---|
| Signal Strength | High (specifically for off-market, cash deals) |
| Prediction Window | 1-2 months |
| Data Source | Property Tax Records — mailing address changed to out-of-state + Probate filing or obituary match |
| Key Indicator | City code enforcement warning for overgrown grass or peeling paint — #1 indicator of heir who cannot manage the property |

---

## The 6 Core Trigger Patterns

### Pattern 1: The "Divorce Decree" Trigger
- **Pattern:** Joint ownership dissolution without liquidity to buy the other out
- **Characteristic:** Divorce filing where home is primary marital asset and combined post-separation DTI exceeds 50%
- **Signal:** Lis Pendens for divorce, or Quitclaim Deed removing one spouse without corresponding refinance payoff
- **Window:** Average 14 months from divorce filing to distressed sale

### Pattern 2: The "Medical Lien & Credit Card Cascade"
- **Pattern:** Uninsured medical event leading to 90-day credit card delinquency before mortgage goes late
- **Characteristic:** Homeowners aged 55-65 with significant equity but fixed income
- **Signal:** Revolving credit utilization spike from <30% to >80% in one quarter + Medical Collection on credit file
- **Window:** 6-9 months from first medical collection to missed mortgage payment

### Pattern 3: The "Negative Equity Cliff" at ARM Reset
- **Pattern:** Peak-pricing purchase (2020-2021) with 3% down FHA, now underwater
- **Characteristic:** First-time homeowners in Sunbelt markets where HVI is 10%+ below purchase price
- **Signal:** 5/1 ARMs originated 2021 adjusting in 2026 + MLS listing keywords ("short sale," "motivated")
- **Window:** 3-4 months before first missed payment, they list for sale

### Pattern 4: The "Inheritance Tax & Disrepair" Sale
- **Pattern:** Death of homeowner, heir lives out of state with low income
- **Characteristic:** Free-and-clear property or small reverse mortgage balance
- **Signal:** Obituary + tax bill mailing address change to different state + code violation
- **Window:** 1-2 months from code violation to listing

### Pattern 5: The "Self-Employed Tax Lien"
- **Pattern:** 1099 income earner with IRS lien filed against property
- **Characteristic:** Small business owners who had high 2021 income, spent cash, owe back taxes
- **Signal:** Notice of Federal Tax Lien in public records
- **Window:** 3-6 months before IRS levy forces sale

### Pattern 6: The "Strategic Pre-Foreclosure" Demographic
- **Pattern:** High-education, high-equity homeowner who has NOT missed a payment
- **Characteristic:** Credit score >720, property value down 20%+, remote work mandate ended
- **Signal:** MLS keywords ("seller will consider short sale," "motivated," "back on market due to buyer financing")
- **Window:** Burning $3,000+/month carrying costs on empty house; lists before missing payment to protect credit

---

## Composite Signal Scoring

Cross-reference these three data points to find distressed sellers before the NOD hits public record:

| Data Source | Trigger Event | Lead Time to Sale |
|---|---|---|
| Credit Bureau | 90+ day late on Credit Card (mortgage still current) | 6-9 months |
| County Recorder | Quitclaim Deed (divorce) or Federal Tax Lien | 3-6 months |
| Property Tax Record | Mailing address changed to out-of-state (inheritance) | 1-2 months |

### Scoring Framework

When multiple signals overlap on a single property/owner, score as follows:

| Signals Present | Distress Probability | Action |
|---|---|---|
| 1 signal | 10-15% | Monitor — add to watch list |
| 2 signals (same category) | 20-25% | Warm lead — research deeper |
| 2 signals (different categories) | 30-35% | Hot lead — initiate outreach |
| Anchor Signal (Quitclaim + CC Derog) | ~40% | Priority lead — immediate outreach |
| 3+ signals across categories | 50%+ | Critical — expect sale within 6 months |

---

## The Anchor Signal

**The single most reliable composite indicator:**

> Quitclaim Deed (divorce) followed by a Credit Card Derogatory 9 months later. This profile has a near **40% likelihood** of a distressed sale within 12 months.

**Why it works:** The Quitclaim Deed confirms the household income has been cut. The 9-month delay to credit card derogatory confirms the remaining spouse exhausted savings trying to maintain the home solo. The mortgage is next. They know it. They will sell.

**Detection sequence:**
1. County Recorder: Quitclaim Deed filed (removing one spouse)
2. Wait 6-12 months
3. Credit Bureau: 90+ day derogatory on revolving credit
4. No new mortgage recorded (failed to refinance)
5. → **Flag as Priority Lead**
