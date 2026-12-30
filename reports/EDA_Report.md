# Exploratory Data Analysis & Business Intelligence Report

## 1. Project introduction

This report presents Task 2 of the ApexPlanet Data Analytics Internship. It examines the supplied sales workbook using descriptive statistics, univariate visualizations, executed SQLite queries, correlation analysis, and a static dashboard.

## 2. Objectives

- Verify the workbook structure, types, missing values, duplicate records, identifier behavior, and sales calculation.
- Summarize numerical and categorical variables and interpret their distributions.
- Use SQL to answer business questions supported by the available fields.
- Explore multivariate relationships and state their limitations.
- Communicate verified row-level findings in a static dashboard.

## 3. Dataset and tools

The source file is `dataset/ApexPlanet_DataAnalytics_Dataset.xlsx`, worksheet `Sales_Dataset`. It contains **1,000 rows and 12 columns**:

`Order_ID`, `Order_Date`, `Customer_ID`, `Customer_Name`, `Age`, `Gender`, `City`, `Product`, `Category`, `Quantity`, `Unit_Price`, and `Total_Sales`.

The analysis uses Python 3.12, pandas, NumPy, Matplotlib, Seaborn, SciPy, openpyxl, Jupyter, and SQLite. The original workbook is preserved and is not modified. Customer names and identifier values are not included in report tables or visualizations.

Pandas reads the identifier and categorical fields, including `Order_Date`, as strings; dates parse successfully for analysis. `Age` and `Unit_Price` are floating-point values, `Quantity` is integer, and `Total_Sales` is floating point.

## 4. Data inspection and quality

| Check | Verified result |
|---|---:|
| Rows and columns | 1,000 × 12 |
| Completely duplicated rows | 0 |
| Missing `Age` | 20 |
| Missing `City` | 13 |
| Distinct non-missing `Customer_ID` values | 947 |
| Repeated `Customer_ID` rows after first occurrence | 53 |
| Distinct `Order_ID` values | 992 |
| Repeated `Order_ID` rows after first occurrence | 8 |
| Unparseable order dates | 0 |
| Date range | 2025-01-01 to 2026-01-01 |
| Non-positive quantity, unit price, or total sales | 0 |
| `Total_Sales` mismatch vs. `Quantity × Unit_Price` (tolerance 1e-6) | 0 |

One `Order_ID` occurs in nine non-duplicate rows spanning **nine different customer IDs and nine different dates**. This is an identifier collision, not a defensible nine-line order. The field must not be used as a unique order key or for order-level averages. Repeated `Customer_ID` values are consistent with customers appearing in multiple sales records and do not constitute duplicate rows.

The maximum absolute discrepancy between `Total_Sales` and the quantity-price product is approximately `5.82e-11`, consistent with floating-point representation. The workbook does not state a currency.

## 5. Descriptive statistics

Numerical statistics use non-missing values. Standard deviation and variance are the sample estimates (`ddof=1`). The Tukey IQR rule uses 1.5 × IQR fences; flags are not removed from the data.

| Variable | N | Mean | Median | Mode | Std. dev. | Variance | Min | Max | Range | Q1 | Q3 | IQR | IQR flags |
|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Age | 980 | 41.36 | 41 | 30 | 13.82 | 191.06 | 18 | 65 | 47 | 30 | 54 | 24 | 0 |
| Quantity | 1,000 | 5.44 | 5 | 4, 5, 6 | 2.84 | 8.06 | 1 | 10 | 9 | 3 | 8 | 5 | 0 |
| Unit_Price | 1,000 | 25,486.78 | 25,398.74 | No repeated value | 14,179.40 | 2.01 × 10⁸ | 145.78 | 49,997.53 | 49,851.75 | 13,895.72 | 37,512.38 | 23,616.66 | 0 |
| Total_Sales | 1,000 | 139,399.44 | 108,594.03 | No repeated value | 114,100.05 | 1.30 × 10¹⁰ | 437.34 | 493,677.50 | 493,240.16 | 47,066.63 | 203,722.88 | 156,656.25 | 19 |

Every observed unit price and total sales value occurs only once, so there is no informative repeated-value mode for those variables. The 19 `Total_Sales` flags are all above the upper IQR fence (approximately 438,707.26); they remain in the dataset because a statistical flag alone does not demonstrate an error.

### Categorical frequency summary

- **Gender:** Male 511 (51.1%); Female 489 (48.9%).
- **City:** eight observed cities; 13 records (1.3%) have missing city. Among observed values, Patna has the most records (135) and Pune the fewest (99).
- **Product:** Mobile 184, Book 178, Laptop 170, Chair 159, Shoes 156, Rice 153.
- **Category:** Electronics 354, Education 178, Furniture 159, Fashion 156, Grocery 153.

## 6. Univariate analysis

The numerical histograms and box plots are in [numeric_univariate.png](../visualizations/numeric_univariate.png); categorical frequency charts are in [categorical_univariate.png](../visualizations/categorical_univariate.png).

- **Age:** observed ages span 18–65 and center near 41. Missing ages limit age-specific analysis; no age values are IQR outliers.
- **Quantity:** values span 1–10, with median 5 and three tied modes (4, 5, and 6). No values are IQR outliers.
- **Unit price:** values span approximately 145.78–49,997.53. A currency is not inferred from the numeric values.
- **Total sales:** the mean is higher than the median, and the histogram/box plot show a right tail. Nineteen high values are IQR flags; they are retained.
- **Categories:** gender is nearly balanced by record count. City missingness is kept visible. Product and category frequencies describe record counts, not revenue share.

## 7. SQL business questions and findings

SQLite uses one `sales_records` table with a generated row key. `Customer_Name` is excluded because none of the questions needs it. The flat source does not support a meaningful join, so no artificial tables or joins were introduced. The SQL is in [business_questions.sql](../sql/business_questions.sql); every query was executed and its output saved under [query_results/](../sql/query_results/).

### Q1 — What are the overall sales-record, customer, quantity, and revenue totals?

**SQL approach:** aggregate all rows; count distinct customer IDs and report distinct order-ID values only as a diagnostic. Average sales is defined per worksheet row.

**Result:** 1,000 records, 947 distinct customer IDs, 992 distinct order-ID values, 5,435 total quantity, 139,399,439.65 total revenue, and 139,399.44 average revenue per record.

**Interpretation:** these are sales-record metrics, not order totals. The order identifier collision prevents reliable unique-order counting.

### Q2 — Which categories contribute the most sales revenue and quantity?

**SQL approach:** group records by category and aggregate record count, quantity, total revenue, and average sales per record.

**Result:** Electronics leads with 50,778,581.70 revenue (36.43% of total), followed by Education at 25,031,689.40. Fashion is lowest at 19,835,895.79.

**Interpretation:** Electronics is the largest category by recorded revenue and quantity (1,978). This is a descriptive contribution, not a profit comparison; costs and margins are absent.

### Q3 — Which products generate the most revenue and units sold?

**SQL approach:** group by product and category; compare revenue and summed quantity.

**Result:** Laptop has the highest revenue (25,443,008.51); Mobile is close at 25,335,573.19. Mobile has the highest quantity (1,008), while Shoes has the lowest product revenue (19,835,895.79).

**Interpretation:** the highest-revenue product is not the highest-quantity product, consistent with differences in recorded unit prices. Revenue values have unspecified currency/units.

### Q4 — How do recorded sales vary by city?

**SQL approach:** group by city, map missing values to an explicit `(Missing)` label, and aggregate record count, revenue, and quantity.

**Result:** Patna leads at 19,285,966.89 (13.84% of total); Kolkata is next at 18,884,349.57. Thirteen missing-city records account for 1,540,617.54.

**Interpretation:** city totals reflect only the records and fields supplied. Missing-city revenue remains visible rather than being silently dropped or assigned to a city.

### Q5 — What is the monthly sales revenue trend?

**SQL approach:** group parsed ISO order-date strings by year and month.

**Result:** March 2025 is the highest month at 13,059,899.94. September 2025 is the lowest complete month at 9,179,896.29. January 2026 contains five records and 809,389.99.

**Interpretation:** January 2026 is partial and should not be compared directly with full months. The available period is 2025-01-01 through 2026-01-01.

### Q6 — How do recorded sales and revenue compare by gender?

**SQL approach:** group by the provided gender field and aggregate counts, revenue, mean row sales, and quantity.

**Result:** Male records sum to 72,463,550.63 (51.98% of revenue; 511 records); Female records sum to 66,935,889.02 (48.02%; 489 records).

**Interpretation:** the record totals are close. These aggregate differences do not establish a causal relationship or describe customers outside this workbook.

### Q7 — Which categories have total revenue above the average category revenue?

**SQL approach:** group by category and use `HAVING` against the average of category totals.

**Result:** Electronics is the only category above the mean category revenue (27,879,887.93), at 50,778,581.70.

**Interpretation:** this is a relative ranking within these five categories, not a target, benchmark, or profitability measure.

## 8. Multivariate analysis and correlation

The [Pearson heatmap](../visualizations/correlation_heatmap.png) and [scatter plots](../visualizations/multivariate_relationships.png) are produced in the notebook. Pairwise correlations use available complete observations; age-related pairs omit the 20 rows with missing age.

| Pair | Pearson r | Spearman ρ | Interpretation |
|---|---:|---:|---|
| Quantity — Total_Sales | 0.647 | 0.647 | Moderate positive association |
| Unit_Price — Total_Sales | 0.686 | 0.711 | Moderate positive association |
| Age — Total_Sales | 0.001 | -0.006 | No meaningful association in this dataset |
| Quantity — Unit_Price | 0.022 | 0.020 | Negligible association |

The sales correlations are expected in part because `Total_Sales = Quantity × Unit_Price`; they are not independent business discoveries. Correlation is not causation. Age relationships are descriptive at the record level and should not be generalized to customers or a broader population.

## 9. Dashboard

The high-resolution [static dashboard](../dashboard/sales_dashboard.png) summarizes total revenue, quantity, distinct customer IDs, product/category counts, and average sales per record. It also compares category, product, city, monthly, gender, and product-quantity totals. It flags January 2026 as partial and labels revenue in unspecified dataset units.

## 10. Business insights

1. Electronics contributes the largest revenue share (36.43%) in this workbook.
2. Laptop ranks first by product revenue, while Mobile ranks first by quantity.
3. City revenue is fairly distributed among the observed city groups; Patna is highest, and missing city data is small but non-zero.
4. March 2025 is the strongest complete month by revenue in the observed period; January 2026 is incomplete.
5. The workbook supports descriptive sales comparisons, but not profit, margin, customer lifetime value, or reliable unique-order analysis.

## 11. Limitations

- Only 1,000 rows from a single supplied workbook are analyzed; representativeness is unknown.
- Currency and units are unspecified.
- Twenty ages and thirteen cities are missing.
- One order identifier is reused across unrelated customers and dates, making order-level metrics unsafe.
- January 2026 contains only five records and is a partial month.
- The dataset lacks costs, discounts, returns, and other inputs needed for profitability or causal analysis.
- Repeated customer IDs are used only for distinct-customer counts; no customer names or customer-level ranking is published.
- IQR outliers are statistical flags and have not been removed or independently validated as errors.

## 12. Conclusion

The project verifies the workbook’s structure and sales arithmetic, identifies missing data and an order-ID integrity issue, and provides reproducible row-level descriptive, SQL, correlation, and dashboard analyses. Findings are bounded by the workbook’s data quality and avoid unsupported order, currency, profit, and causal claims.
