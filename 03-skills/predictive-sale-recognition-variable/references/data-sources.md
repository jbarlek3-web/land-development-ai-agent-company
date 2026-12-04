# Data Sources — Predictive Sale Recognition Variable

## Table of Contents
1. [Public Record Sources](#public-record-sources)
2. [Credit & Financial Indicators](#credit--financial-indicators)
3. [Property & Tax Records](#property--tax-records)
4. [Behavioral & Market Signals](#behavioral--market-signals)
5. [Cross-Reference Matrix](#cross-reference-matrix)

---

## Public Record Sources

### County Recorder / Register of Deeds
- **What to find:** Quitclaim Deeds, Lis Pendens (divorce/lawsuit), Federal Tax Liens, Notices of Default (NOD), mortgage assignments, deed transfers
- **Access:** County recorder websites, bulk data via FOIA requests, third-party aggregators (PropertyShark, DataTree, ATTOM)
- **Key fields:** Grantor/Grantee names, recording date, document type, parcel ID, consideration amount
- **Signal extraction:** Quitclaim Deed without corresponding new mortgage within 90 days = divorce transfer without refinance

### Probate Court Records
- **What to find:** Probate filings, estate administration, Letters Testamentary
- **Access:** County probate court websites, state judiciary portals
- **Key fields:** Decedent name, filing date, executor name/address, real property listed in estate
- **Signal extraction:** Match decedent name to property owner → flag if executor address is out-of-state

### Code Enforcement / Municipal Violations
- **What to find:** Property maintenance violations, overgrown vegetation, structural complaints
- **Access:** City/county code enforcement portals, FOIA requests
- **Key fields:** Property address, violation type, date issued, compliance status
- **Signal extraction:** Maintenance violation on a property with recent probate filing or out-of-state owner = heir cannot manage property

---

## Credit & Financial Indicators

### Credit Bureau Signals (Indirect — via behavioral proxies)
Direct credit pulls require permissible purpose. Use these observable proxies instead:

- **Revolving credit utilization spike:** Not directly observable without a pull, but behavioral proxies include:
  - Sudden appearance of medical collection in public records
  - IRS tax lien filing (indicates cash flow crisis)
  - Multiple new hard inquiries on credit (visible via marketing lists)
- **Pre-mover data:** Marketing list providers (Melissa Data, InfoUSA) sell "pre-mover" flags based on credit header address changes
- **Mortgage delinquency:** Not public until NOD is filed, but pre-foreclosure lists from servicers are available through list brokers

### IRS Tax Liens
- **What to find:** Notice of Federal Tax Lien (NFTL)
- **Access:** County recorder (filed as public record), IRS lien search
- **Key fields:** Taxpayer name, lien amount, filing date, property description
- **Signal extraction:** Fresh NFTL on a property with existing mortgage = immediate liquidity crisis, 3-6 month sale window

---

## Property & Tax Records

### County Assessor / Tax Collector
- **What to find:** Owner name, mailing address, assessed value, tax payment status, exemptions
- **Access:** County assessor websites, bulk downloads, GIS portals
- **Key fields:** Owner name, situs address, mailing address, homestead exemption status, tax delinquency
- **Signal extraction:**
  - Mailing address ≠ situs address (especially out-of-state) = absentee owner or heir
  - Homestead exemption removed = owner no longer occupying
  - Tax delinquency = cash flow problem

### Mortgage Origination Data (HMDA)
- **What to find:** Loan type (FHA/VA/conventional), origination year, LTV at origination, property type
- **Access:** CFPB HMDA data (public), ATTOM, CoreLogic
- **Key fields:** Loan amount, property value at origination, loan type, origination date
- **Signal extraction:** FHA 96.5% LTV originated 2020-2021 in declining market = negative equity candidate

---

## Behavioral & Market Signals

### MLS / Listing Data
- **What to find:** Listing keywords, days on market, price reductions, listing status changes
- **Access:** MLS (via agent access), Zillow/Redfin/Realtor.com scraping, ATTOM
- **Key signals:**
  - Keywords: "short sale," "motivated," "as-is," "seller will consider," "back on market"
  - Price reduction >10% within first 30 days
  - Status change: Active → Withdrawn → Active (panic re-listing)
  - DOM >90 in a <30 DOM market

### Rental Permit / Landlord Registration
- **What to find:** New rental permits filed by owner-occupants
- **Access:** City housing department, rental registration portals
- **Signal extraction:** Owner-occupied home (homestead exemption) + new rental permit = "Accidental Landlord" — 12-18 month pipeline to distressed sale

### Obituary Data
- **What to find:** Death of property owner or spouse
- **Access:** Legacy.com, local newspaper obituary sections, Social Security Death Index
- **Signal extraction:** Match deceased name to property owner records → cross-reference with tax mailing address change

---

## Cross-Reference Matrix

The power of PSRV is in combining signals across categories. Use this matrix to identify which sources to cross-reference for each trigger pattern:

| Trigger Pattern | Primary Source | Secondary Source | Tertiary Source |
|---|---|---|---|
| Divorce Decree | County Recorder (Quitclaim) | Credit Bureau (CC derog 9mo later) | MLS (new listing 12-14mo later) |
| Medical Cascade | Credit Bureau (utilization spike) | Public Records (medical collection) | MLS ("motivated" listing) |
| Negative Equity Cliff | HMDA (FHA 2021 vintage) | Zillow HVI (market decline) | MLS (short sale keywords) |
| Inheritance & Disrepair | Probate Court + Obituary | Tax Records (mailing address change) | Code Enforcement (violations) |
| Self-Employed Tax Lien | County Recorder (NFTL) | Tax Records (delinquency) | MLS ("fast close" keywords) |
| Strategic Pre-Foreclosure | MLS (keywords + high DOM) | Credit Bureau (720+ FICO, no lates) | Tax Records (absentee mailing) |
