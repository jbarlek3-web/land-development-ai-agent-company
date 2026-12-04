# Retail Gap Analysis (Leakage/Surplus Analysis)

## Purpose

Retail Gap Analysis, also known as Leakage/Surplus Analysis, Void Analysis, or Supply & Demand Analysis, identifies unmet retail demand ("leakage") or oversupply ("surplus") within a defined local market. This study is crucial for understanding retail opportunities and saturation, guiding decisions on new business development or identifying optimal tenants for a property [1].

## Key Concepts

*   **Leakage (Opportunity)**: Occurs when local demand for specific goods or services exceeds the local supply. Residents are spending money outside their community, signaling a need for new businesses or expansion of existing ones in those categories.
*   **Surplus (Saturation)**: Occurs when local supply exceeds local demand. The market may be attracting non-residents, or it is oversaturated, indicating potential challenges for new entrants in those categories.

## Workflow

The analysis follows a structured approach:

1.  **Define the Trade Area**: Establish the geographic area the business would serve. This can be defined by a specific drive time (e.g., 10-minute drive), a radius (e.g., 5-mile radius), or a specific neighborhood or zip code [1].

2.  **Calculate Potential Demand (Spending Power)**: Estimate how much money residents within the defined trade area *should be spending* on specific retail categories. This is derived from:
    *   **Demographic Data**: Population, household income levels, age distribution [2].
    *   **Consumer Expenditure Surveys**: Data from sources like the Bureau of Labor Statistics (BLS) Consumer Expenditure Survey or Census Bureau data, which provide average spending patterns for various categories (e.g., "Full-Service Restaurants," "Hardware Stores") [3, 4].

3.  **Inventory Local Supply (Actual Sales)**: Aggregate the estimated annual sales of all existing businesses within the trade area for each retail category. Data sources often include:
    *   **Business Census Data**: Economic Census data provides sales figures by industry [4].
    *   **Sales Tax Receipts**: Local or state tax commissions can provide sales tax collections by industry classification (e.g., SIC or NAICS codes) [3].

4.  **Calculate the "Gap"**: The gap is determined by subtracting the actual supply from the potential demand.

    `Gap = Potential Demand (Step 2) - Actual Supply (Step 3)`

    *   A **positive** gap indicates **leakage** (unmet demand).
    *   A **negative** gap indicates **surplus** (market saturation).

5.  **Qualitative Validation**: Supplement quantitative findings with qualitative checks. This involves assessing if observed leakage is genuinely an opportunity or if it exists because a major competitor is located just outside the defined trade area boundary, or if the local population prefers to travel for certain goods/services [1].

## Data Sources & Tools

*   **Demographic Data**: U.S. Census Bureau (population, income, age, household data) [2].
*   **Consumer Expenditure Data**: Bureau of Labor Statistics (BLS) Consumer Expenditure Survey [4].
*   **Business Sales Data**: U.S. Economic Census, local sales tax data (e.g., state tax commissions) [3, 4].
*   **Geospatial Analysis**: GIS software (e.g., ArcGIS Business Analyst) for defining trade areas and visualizing data [5].
*   **Mobile Location Data**: Tools like Placer.ai can provide insights into foot traffic patterns and competitor analysis [1].

## Integration with HBU Analysis

Retail Gap Analysis directly informs the **Market Feasibility** component of a Highest and Best Use study. Identifying significant leakage in specific retail categories can highlight viable and maximally productive retail uses for a property, while a surplus might indicate that a retail HBU is not optimal.

## References

[1] "Void Analysis - A Step-by-Step Guide." *Placer.ai*, [https://www.placer.ai/guides/void-analysis](https://www.placer.ai/guides/void-analysis).
[2] "Demographic Intelligence skill description." *Manus Knowledge Base*.
[3] Barta, Suzette D., and Mike D. Woods. "Gap Analysis as a Tool for Community Economic Development." *Oklahoma State University Extension*, March 2017, [https://extension.okstate.edu/fact-sheets/gap-analysis-as-a-tool-for-community-economic-development](https://extension.okstate.edu/fact-sheets/gap-analysis-as-a-tool-for-community-economic-development).
[4] "Monthly Retail Trade - Sales Report." *U.S. Census Bureau*, [https://www.census.gov/retail/sales.html](https://www.census.gov/retail/sales.html).
[5] "Perform a void analysis—ArcGIS Business Analyst help." *ArcGIS Business Analyst*, [https://doc.arcgis.com/en/business-analyst/web/void-analysis.htm](https://doc.arcgis.com/en/business-analyst/web/void-analysis.htm).
