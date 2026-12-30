# ApexPlanet Data Analytics Internship — Task 2

**Exploratory Data Analysis (EDA) & Business Intelligence**

This project analyzes the supplied sales workbook using descriptive statistics, SQLite business questions, multivariate analysis, and a static dashboard. It is designed to be reproducible in Python 3.12 and to keep reported findings traceable to the source data.

## Project objectives

- Inspect the workbook structure and document data-quality limitations.
- Summarize numerical and categorical variables with clear univariate visualizations.
- Answer seven business questions using executed SQLite queries and saved CSV results.
- Explore numerical associations without presenting correlation as causation.
- Present key row-level sales metrics in a static dashboard.

## Dataset

The source workbook is `dataset/ApexPlanet_DataAnalytics_Dataset.xlsx`, worksheet `Sales_Dataset`. It contains 1,000 rows and 12 columns: order and customer identifiers, order date, age, gender, city, product, category, quantity, unit price, and total sales.

The workbook does not specify a currency. Revenue figures are therefore shown in dataset units without a currency symbol. `Total_Sales` matches `Quantity × Unit_Price` to within floating-point precision for all rows.

**Important identifier limitation:** one `Order_ID` appears in nine rows across nine different customers and dates. It cannot safely identify unique orders. Metrics are labeled as sales-record/row-level metrics; the project does not count these identifiers as orders or use them to group line items.

## Key verified findings

- Total recorded revenue: **139,399,439.65** dataset units across **1,000** rows; total quantity: **5,435**.
- **947** distinct customer IDs, **6** products, and **5** categories.
- Electronics is the highest-revenue category (**50,778,581.70**, 36.43% of total).
- Laptop leads product revenue (**25,443,008.51**); Mobile has the highest quantity (**1,008**).
- Patna has the highest recorded city revenue (**19,285,966.89**). Thirteen rows have no city and remain visible as “(Missing)” in the analysis.
- March 2025 has the highest monthly revenue (**13,059,899.94**). January 2026 contains only five rows and is treated as a partial month.
- Twenty ages and thirteen cities are missing; no full rows are duplicated. Nineteen `Total_Sales` values are above the Tukey IQR upper fence and are retained as flags, not discarded data.

## Visual previews

### Static dashboard

![Sales performance dashboard](dashboard/sales_dashboard.png)

### Supporting analysis charts

![Univariate numerical distributions](visualizations/numeric_univariate.png)

![Univariate categorical frequencies](visualizations/categorical_univariate.png)

![Correlation heatmap](visualizations/correlation_heatmap.png)

![Multivariate relationships](visualizations/multivariate_relationships.png)

## Repository structure

```text
dataset/                 Original Excel workbook (preserved)
notebooks/               Executed EDA notebook
src/                     Workbook loader and descriptive-analysis helpers
sql/
  schema.sql             SQLite sales-record schema
  business_questions.sql Seven documented business questions
  build_database.py      Rebuilds the local SQLite database
  run_queries.py         Executes queries and exports result CSVs
  query_results/         Verified CSV outputs for every SQL question
dashboard/
  create_dashboard.py    Builds the static PNG from query results
  sales_dashboard.png    High-resolution dashboard export
visualizations/          EDA, distribution, and multivariate charts
reports/
  EDA_Report.md          Detailed findings, methods, and limitations
  LinkedIn_Showcase_Outline.md
requirements.txt         Reproducible Python dependencies
```

The generated SQLite database (`sql/sales_analysis.sqlite`) is excluded from Git and can be recreated from the source workbook. It omits `Customer_Name`, which is not needed for the business questions. Query outputs do not contain customer names or IDs.

## Technology

- Python 3.12
- pandas, NumPy, Matplotlib, Seaborn, SciPy, and openpyxl
- Jupyter Notebook
- SQLite (Python standard library); SQLTools can optionally be used in VS Code

## Run the project

From the repository root in PowerShell:

```powershell
# Activate the existing environment, or create one if starting from a fresh clone:
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt

# Execute/open the EDA notebook
jupyter notebook notebooks\exploratory_data_analysis.ipynb

# Build the local SQLite database, execute all seven queries, and export CSV results
python sql\build_database.py
python sql\run_queries.py

# Rebuild the static dashboard from the verified SQL results
python dashboard\create_dashboard.py
```

If `python` is not available on `PATH`, call `.venv\Scripts\python.exe` directly. The database build and query scripts can be rerun; the database is rebuilt from the original workbook and result CSVs are refreshed.

## SQL business questions

The executed questions cover:

1. Overall sales-record totals, distinct customer IDs, quantities, and average row value.
2. Revenue and quantity by category.
3. Revenue and quantity by product.
4. Revenue by city, with missing cities explicit.
5. Monthly revenue trend.
6. Sales and revenue by gender.
7. Categories whose total revenue exceeds the average category total.

The dataset is a single flat table, so the queries use aggregations and filters rather than inventing tables or unsupported joins. Full query text is in `sql/business_questions.sql`; results are in `sql/query_results/`.

## Deliverables and methodology

- [Executed EDA notebook](notebooks/exploratory_data_analysis.ipynb)
- [EDA report](reports/EDA_Report.md)
- [SQLite schema](sql/schema.sql), [business questions](sql/business_questions.sql), and executed [CSV results](sql/query_results/)
- [Dashboard image](dashboard/sales_dashboard.png) and reproducible [dashboard script](dashboard/create_dashboard.py)
- [Video showcase outline](reports/LinkedIn_Showcase_Outline.md)

Missing values are reported rather than silently imputed or dropped. Customer names are excluded from analytical tables, outputs, and visualizations. IQR outliers are identified for review but retained. The report distinguishes worksheet-row metrics from order-level metrics because the workbook's `Order_ID` field is not unique.
