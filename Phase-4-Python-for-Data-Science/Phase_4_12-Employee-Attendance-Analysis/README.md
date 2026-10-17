# Employee Attendance Analysis

## 1. Project Overview

This project analyzes a synthetic employee attendance dataset to practice the end-to-end data analysis workflow using Python. The dataset intentionally contains data-quality issues that must be identified and handled before drawing conclusions.

The analysis focuses on:
- Cleaning and standardizing attendance records.
- Identifying missing values, duplicates, and invalid time values.
- Calculating recorded working hours.
- Comparing attendance patterns across departments.
- Investigating daily absence trends.
- Communicating findings and limitations through tables and visualizations.

## 2. Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Jupyter Notebook

## 3. Project Structure

```text
Phase_4_12-Employee-Attendance-Analysis/
├── data/
│   └── employee_attendance_raw.csv
├── notebooks/
│   └── employee_attendance_analysis.ipynb
├── generate_attendance_data.py
└── README.md
```

## 4. Dataset Description

The dataset is synthetically generated and contains employee attendance records for January 2026.

The raw dataset contains **155 rows and 7 columns**, including five duplicate rows.

| Column | Description |
|---|---|
| `Record_ID` | Attendance record identifier |
| `Employee_ID` | Employee identifier |
| `Department` | Employee department |
| `Attendance_Date` | Date of attendance |
| `Clock_In` | Recorded clock-in time |
| `Clock_Out` | Recorded clock-out time |
| `Status` | Attendance status |

The dataset includes statuses such as Present, Late, Absent, and On Leave.

## 5. Data Cleaning and Preparation

The following steps were performed:

1. Created a working copy of the raw dataset to preserve the original data.
2. Removed five duplicate records, reducing the dataset from 155 to 150 rows.
3. Standardized department names and attendance status labels.
4. Converted mixed-format date strings into a consistent datetime format.
5. Identified three invalid clock-in values and converted them to missing values.
6. Retained four missing employee IDs after duplicate removal rather than inventing identifiers.
7. Preserved missing clock-in and clock-out values where information was unavailable.
8. Created an `Invalid_Clock_In` flag to track invalid clock-in values.
9. Parsed clock-in and clock-out values into `Clock_In_Time` and `Clock_Out_Time`.
10. Calculated `Working_Hours` by subtracting clock-in time from clock-out time.

The final working DataFrame, `clean_df`, contains **150 rows and 11 columns**. The additional columns are derived fields used for validation and analysis.

## 6. Analysis Performed

### Department-level attendance analysis

Calculated attendance record counts by department, including Present, Late, Absent, and On Leave records. Calculated a record-level absence rate using:

`Absence Rate (%) = Absent Records / Total Attendance Records × 100`

### Working-hours analysis

Calculated the average and median recorded working duration by department using records with valid clock-in and clock-out times.

### Daily attendance analysis

Aggregated attendance statuses by date and plotted daily absence counts to identify dates that warranted further investigation.

## 7. Key Findings

### Department-level attendance

- HR had the highest record-level absence rate at **14.29%**.
- IT had the lowest record-level absence rate at **10.34%**.
- The difference between these rates was approximately **3.95 percentage points**.

### Recorded working hours

- Operations had the highest average recorded working duration at **8.32 hours**.
- Finance had the lowest average recorded working duration at **7.76 hours**.

### Daily absence patterns

- January 24, 2026, had the highest daily absence count, with four absent records.
- These records were distributed across Finance (two), Sales (one), and HR (one).
- Two of the four records had missing employee IDs.

These findings describe the synthetic dataset and should not be interpreted as evidence of actual employee behavior.

## 8. Data Quality and Limitations

- Missing employee IDs prevent reliable employee-level identification for affected records.
- Missing and invalid time values reduce the number of records available for working-hours analysis.
- Working hours represent the difference between clock-out and clock-in times; break durations are not deducted.
- Daily record counts vary, which affects comparisons between dates.
- The record-level absence rate uses all attendance records as its denominator. It is not necessarily equivalent to an organization's official absence-rate KPI.
- The dataset is synthetic and cannot establish real-world causes or relationships.

## 9. How to Run the Project

1. Open the project folder in VS Code.
2. Ensure Python and the required libraries are installed.
3. Open `notebooks/employee_attendance_analysis.ipynb`.
4. Select the appropriate Python environment or virtual environment as the notebook kernel.
5. Restart the kernel and run all notebook cells in order.

To regenerate the synthetic dataset, run the following command from the project root:

```bash
python generate_attendance_data.py
```

Regenerating the dataset may overwrite the existing CSV, so retain a copy if you want to preserve the current analysis inputs.

## 10. Project Outcome

This project demonstrates a practical data analysis workflow: generating data, inspecting data quality, cleaning records, engineering features, aggregating results, visualizing patterns, and documenting conclusions with appropriate limitations.
