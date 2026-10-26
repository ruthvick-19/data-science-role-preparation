# Phase 6: EDA & Business Analytics

## Project Overview
This phase focuses on exploratory data analysis (EDA), data quality, business metrics, customer segmentation, visualization, and communicating analytical findings.

## Dataset
**Online Retail II** from the UCI Machine Learning Repository.

- Source: https://archive.ics.uci.edu/dataset/502/online+retail+ii
- Format: Excel workbook
- Original sheets: Year 2009-2010 and Year 2010-2011
- Combined raw records: 1,067,371
- Columns: 8

The original dataset is stored locally and excluded from Git tracking.

## Project Structure

- `data/` — Local dataset files; raw data is excluded from Git.
- `notebooks/` — Jupyter notebooks for analysis.
- `README.md` — Project overview, findings, and progress.

## Progress

### Topic 6.1: EDA Methodology — Completed
- Inspected the workbook structure, column names, data types, and date coverage.
- Compared the two source sheets.
- Profiled missing values and exact duplicate rows.
- Investigated cancellation-style invoice identifiers and unusual quantities and prices.
- Identified overlapping records between the two sheets.
- Documented initial findings and outstanding data-quality questions.

### Next: Topic 6.2 — Univariate Analysis
Analyze individual variables using summary statistics, distributions, frequency counts, and outlier investigation.

## Important Notes
The raw data has not been cleaned or modified. Duplicate records, missing values, and unusual transaction values require further investigation before reliable business metrics can be calculated.