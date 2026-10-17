import random
import pandas as pd
from pathlib import Path

random.seed(102)

project_dir = Path(__file__).resolve().parent
data_dir = project_dir / "data"
data_dir.mkdir(parents=True,exist_ok=True)

employees=[
    {"Employee_ID": "E101", "Department": "Sales"},
    {"Employee_ID": "E102", "Department": "HR"},
    {"Employee_ID": "E103", "Department": "IT"},
    {"Employee_ID": "E104", "Department": "Finance"},
    {"Employee_ID": "E105", "Department": "Operations"},
    {"Employee_ID": "E106", "Department": "Sales"},
    {"Employee_ID": "E107", "Department": "IT"},
    {"Employee_ID": "E108", "Department": "HR"},
    {"Employee_ID": "E109", "Department": "Finance"},
    {"Employee_ID": "E110", "Department": "Operations"},
]

dates = pd.date_range(
    start="2026-01-05",
    periods=20,
    freq="D"
)
records = []

for i in range(150):
    employee = random.choice(employees)
    attendance_date = random.choice(dates)
    status = random.choices(
        ["Present","Absent","Late","On Leave"],
        weights=[70, 10, 12, 8],
        k=1
    )[0]

    clock_in_hour = random.choice([8,9,9,10])
    clock_in_minute = random.choice([0,15,30,45])

    clock_out_hour = random.choice([16,17,17,18])
    clock_out_minute = random.choice([0,15,30,45])

    clock_in = f"{clock_in_hour:02d}:{clock_in_minute:02d}"
    clock_out = f"{clock_out_hour:02d}:{clock_out_minute:02d}"

    if status in ["Absent","On Leave"]:
        clock_in = None
        clock_out = None

    records.append({
        "Record_ID" : f"R{i+1:04d}",
        "Employee_ID": employee["Employee_ID"],
        "Department": employee["Department"],
        "Attendance_Date": attendance_date.strftime("%Y-%m-%d"),
        "Clock_In":clock_in,
        "Clock_Out":clock_out,
        "Status":status
    })

df = pd.DataFrame(records)

# adding intentional data-quality issues

# Missing employee ID
for idx in random.sample(list(df.index),4):
    df.loc[idx,"Employee_ID"] = None

# Improper Departments
department_variations = {
    "Sales": ["sales", " SALES ", "Sales "],
    "HR": ["hr", " Hr ","HR "],
    "IT": ["it", " IT ", "IT "],
    "Finance": ["finance", " FINANCE ", "Finance "]
}

for idx in random.sample(list(df.index), 12):
    department = df.loc[idx,"Department"]
    df.loc[idx,"Department"] = random.choice(department_variations[department])

# Inconsistent Data formats

for idx in random.sample(list(df.index),10):
    date_value = pd.to_datetime(df.loc[idx,"Attendance_Date"])
    df.loc[idx,"Attendance_Date"] = date_value.strftime("%d/%m/%Y")

# Missing clock-in values
present_indices = df.index[df["Status"].isin(["Present","Late"])].tolist()
for idx in random.sample(present_indices,5):
    df.loc[idx,"Clock_In"] = None

# invalid clock in values
for idx in random.sample(list(df.index),3):
    df.loc[idx,"Clock_In"] = "25:90"

# inconsistent status labels
status_variations = {
    "Present": ["present", " PRESENT ", "Present "],
    "Absent": ["absent", " ABSENT ", "Absent "],
    "Late": ["late", " LATE ", "Late "],
    "On Leave": ["on leave", "ON LEAVE", " On Leave "],
}

for idx in random.sample(list(df.index),10):
    status = df.loc[idx,"Status"]
    df.loc[idx,"Status"] = random.choice(status_variations[status])

# duplicate complete_records
duplicate_rows = df.sample(n=5, random_state=51)
df = pd.concat([df,duplicate_rows],ignore_index=True)

output_path = data_dir/"employee_attendance_raw.csv"
df.to_csv(output_path,index=False)

print("Data created successfully")
print(f"File location : {output_path}")
print(f"Total records: {len(df)}")
print(f"Total columns: {len(df.columns)}")
print("First 5 records:")
print(df.head())
