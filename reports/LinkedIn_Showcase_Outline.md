# LinkedIn Project Showcase Video Outline

**Target duration:** 5–7 minutes
**Audience:** internship evaluators, recruiters, and early-career data professionals

## 0:00–0:35 — Introduction and business question

- Introduce the ApexPlanet Data Analytics Internship Task 2 project.
- State the goal: inspect sales records, identify useful patterns, and communicate them in a reproducible report and dashboard.
- Clarify that the workbook does not specify currency, so revenue is presented in dataset units.

## 0:35–1:15 — Dataset and tools

- Show the `Sales_Dataset` worksheet: 1,000 rows and 12 columns.
- Mention Python 3.12, pandas, NumPy, Matplotlib, Seaborn, SciPy, Jupyter, and SQLite.
- Briefly show the repository structure and how the source workbook is preserved.

## 1:15–2:10 — Data quality and descriptive analysis

- Show the missing-value summary: 20 missing ages and 13 missing cities; no complete duplicate rows.
- Explain the important identifier discovery: one `Order_ID` repeats across nine customers and dates, so the project reports row-level metrics instead of claiming unique orders.
- Show one numerical and one categorical chart; mention that IQR flags are retained, not automatically removed.

## 2:10–3:25 — SQL business questions

- Show the SQLite schema and the saved query result CSVs.
- Highlight total revenue of 139,399,439.65 dataset units across 1,000 rows, 5,435 total quantity, and 947 distinct customer IDs.
- Compare category and product results: Electronics leads category revenue; Laptop leads product revenue while Mobile leads quantity.
- Point out that the monthly query marks January 2026 as partial.

## 3:25–4:20 — Multivariate analysis

- Show the correlation heatmap and selected scatter plots.
- Explain that quantity and unit price have positive associations with sales, but `Total_Sales` is their product; this is expected mathematical coupling, not an independent causal discovery.
- Note that age has near-zero observed correlation with sales records and that correlation does not imply causation.

## 4:20–5:25 — Dashboard walkthrough

- Show the KPI cards and category, product, city, monthly, gender, and quantity charts.
- Explain the row-level average definition and unspecified revenue units.
- Point out missing city values and the partial January month rather than hiding them.

## 5:25–6:00 — Conclusion and reproducibility

- Summarize the value of checking key integrity before computing business metrics.
- Show how the notebook, SQLite scripts, CSV results, and dashboard can be rerun from the repository.
- Close with one limitation: the workbook does not support profit or reliable unique-order analysis without better source data.

## Recording checklist

- Avoid showing customer names, identifiers, or any personal data.
- Use the exported dashboard image and charts rather than scrolling through raw customer records.
- Keep revenue units/currency unspecified and describe all totals as record-level where appropriate.
- Do not present correlation as causation or the IQR flags as confirmed errors.
