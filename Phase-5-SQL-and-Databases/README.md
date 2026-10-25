# Employee Attendance & Workforce Analytics

## Project Overview

This project analyzes employee attendance and recorded working hours using PostgreSQL. It demonstrates how SQL can be used to inspect data, identify data-quality issues, calculate business metrics, rank employees, and compare departments over time.

The dataset is fictional and includes deliberately introduced data-quality anomalies to simulate common challenges encountered during data analysis.

## Business Objectives

The project addresses the following questions:

1. How is the workforce distributed across departments?
2. How does recorded attendance change from month to month?
3. Which employees have the highest and lowest recorded working-hour totals?
4. How do departments compare in attendance volume and validated working hours?
5. Are there missing or unusual working-hour values that could affect analysis?
6. Which employees have no attendance records during the analysis period?

## Dataset Description

**Analysis period:** October 1 – December 31, 2026

The PostgreSQL database is named `employee_analytics` and contains three tables.

### 1. `departments`

Stores department information.

| Column | Description |
|---|---|
| `department_id` | Unique department identifier |
| `department_name` | Department name |

### 2. `employees`

Stores employee information and department assignments.

| Column | Description |
|---|---|
| `employee_id` | Unique employee identifier |
| `employee_name` | Employee name |
| `department_id` | Department reference |

### 3. `attendance`

Stores attendance records and recorded working hours.

| Column | Description |
|---|---|
| `record_id` | Unique attendance record identifier |
| `employee_id` | Employee reference |
| `attendance_date` | Date of the attendance record |
| `working_hours` | Recorded working hours; may be NULL |

### Dataset Summary

- **18 employees** across four departments.
- **1,126 attendance records** covering October through December 2026.
- **17 employees** have at least one attendance record.
- **3 records** have missing working-hour values.
- **2 records** contain unusual working-hour values: 14 and -2 hours.
- One employee, has no attendance records.

## Data Quality and Validation

The dataset includes several cases to demonstrate data-quality checks:

- **Missing values:** Three attendance records have NULL working hours.
- **Unusual values:** One record contains 14 hours, and another contains -2 hours.
- **Missing attendance records:** One employee has no attendance records during the analysis period.
- **Weekend records:** Four original records fall on weekends. They are not automatically classified as invalid because the dataset does not include employee schedules or holiday information.
- **Duplicate records:** Validation found no duplicate employee-date combinations.

### Working-Hour Validation Rule

For validated analyses, working-hour values between 0 and 12 hours, inclusive, are accepted. NULL values and values outside that range are excluded from validated working-hour calculations.

This is a project-specific analytical rule, not a universal definition of valid working hours.

Missing attendance records are not treated as confirmed absences because the dataset does not contain an explicit attendance-status field.

## SQL Analysis

The project uses PostgreSQL features including:

- `SELECT`, `WHERE`, `ORDER BY`, and `GROUP BY`
- Aggregate functions such as `COUNT`, `SUM`, and `AVG`
- `INNER JOIN` and `LEFT JOIN`
- Common Table Expressions (CTEs)
- Window functions, including `RANK()`
- Conditional aggregation using `FILTER`
- Date functions, including `DATE_TRUNC` and `EXTRACT`
- NULL handling using `COALESCE`
- Data-quality validation using conditional logic

## SQL Scripts

All analysis queries are organized in the `sql/Project-Employee_Attendance_Workforce_Analytics` directory.

| File | Purpose |
|---|---|
| `01_schema_and_baseline.sql` | Inspect table sizes, department distribution, date coverage, and employees without attendance |
| `02_data_quality.sql` | Identify duplicates, missing values, unusual working hours, weekend records, and employees without attendance |
| `03_monthly_trends.sql` | Compare monthly attendance and raw versus validated working-hour metrics |
| `04_employee_rankings.sql` | Rank employees using raw and validated recorded working-hour totals |
| `05_department_analysis.sql` | Compare departments overall and by month, including attendance coverage and data quality |

## Key Findings

### Monthly Trends

| Month | Attendance records | Average recorded hours | Raw total hours |
|---|---:|---:|---:|
| October 2026 | 378 | 7.51 | 2,832.00 |
| November 2026 | 357 | 7.50 | 2,678.00 |
| December 2026 | 391 | 7.50 | 2,917.00 |

December has the highest attendance-record count and raw recorded-hour total. November has the lowest values for both measures.

The monthly average remains close to 7.5 hours. However, raw totals include unusual values, so validated totals should be used when comparing working-hour volume.

### Department Comparison

Across the analysis period:

- HR has 333 attendance records and three missing working-hour values.
- IT has 331 attendance records.
- Finance has 264 attendance records.
- Doctor has 198 attendance records across three employees with attendance records.

Department totals reflect recorded data, not necessarily scheduled work or actual employee availability.

### Employee Ranking

The ranking analysis identifies employees with the highest and lowest recorded working-hour totals.

In the raw ranking, Priya has 507 recorded hours, followed by Ananya with 501 hours. The ranking changes when unusual working-hour values are excluded.

These rankings describe recorded hours only. They should not be interpreted as measures of employee productivity or performance.

### Data Quality

The validation queries identify three missing working-hour values and two unusual numeric values. These issues illustrate why data validation should precede business reporting and why analytical assumptions should be documented.

## Limitations

1. The dataset is fictional and does not represent actual employees or organizational performance.
2. Attendance records do not include an explicit status such as Present, Absent, Leave, or Holiday.
3. No employee work schedules or holiday calendar are available.
4. Missing attendance records cannot be conclusively classified as absences.
5. Working-hour validation uses a defined project threshold and may not reflect every organization's policies.
6. Recorded working hours alone cannot establish employee productivity.
7. The dataset does not include salaries, job roles, employment start dates, or other variables needed for broader workforce analysis.

## Tools Used

- PostgreSQL
- pgAdmin 4
- SQL
- Visual Studio Code
- Git and GitHub

## How to Reproduce the Analysis

1. Set up PostgreSQL and pgAdmin 4.
2. Use the `employee_analytics` database with the three tables described above and the project dataset.
3. Open the SQL scripts in the `sql/Project-Employee_Attendance_Workforce_Analytics` directory.
4. Execute the scripts in order, from `01_schema_and_baseline.sql` through `05_department_analysis.sql`.
5. Compare the query outputs with the documented findings and validation rules.

The SQL scripts contain the analysis queries. The database and its data must be available separately before the queries can be executed.

## Conclusion

This project demonstrates an end-to-end SQL analysis workflow: establishing a baseline, validating data quality, analyzing monthly trends, ranking employees, and comparing departments.

It emphasizes not only writing SQL queries, but also interpreting results carefully, documenting assumptions, and recognizing the limitations of the available data.
