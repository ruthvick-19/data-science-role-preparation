import pandas as pd
import numpy as np

def duplicates_info():
    students = pd.DataFrame({
        "Name": ["Asha", "Rahul", "Priya", "Rahul", None, "Neha"],
        "Age": [21, 22, np.nan, 22, 20, 250],
        "Score": [85, 92, 78, 92, np.nan, 88],
        "City": ["Bengaluru", "Mumbai", "Delhi", "Mumbai", "Pune", " bengaluru "]
    })

    print(students.isna().sum().sum())
    print(students.duplicated().sum())
    print(students[students.duplicated(keep=False)])

    print(students.info())
    print(students.describe())
    print(students["City"].unique())
    print("="*60)
    print(students.isna().sum())
    print(students.isna().sum().sum())
    print(students.duplicated().sum())
    print(students[students.duplicated(keep=False)])
    print(students["City"].unique())


def handle_missed_values():
    students = pd.DataFrame({
        "Name": ["Asha", "Rahul", "Priya", "Rahul", None, "Neha"],
        "Age": [21, 22, np.nan, 22, 20, 250],
        "Score": [85, 92, 78, 92, np.nan, 88],
        "City": ["Bengaluru", "Mumbai", "Delhi", "Mumbai", "Pune", " bengaluru "]
    })
    print(students)
    students_dropped = students.dropna(subset=["Name"])
    print(students_dropped)
    students = students.fillna({
        "Name":"Unknown",
        "Score": 0
    })
    print(students)
    students["Age"] = students["Age"].fillna(students["Age"].median())
    print(students.isna().sum())
    print("="*60)
    students = pd.DataFrame({
        "Name": ["Asha", "Rahul", "Priya", "Rahul", None, "Neha"],
        "Age": [21, 22, np.nan, 22, 20, 250],
        "Score": [85, 92, 78, 92, np.nan, 88],
        "City": ["Bengaluru", "Mumbai", "Delhi", "Mumbai", "Pune", " bengaluru "]
    })
    students_no_missing = students.dropna()
    print(students_no_missing)
    students_named = students.dropna(subset=["Name"])
    print(students_named)
    median_age = students["Age"].median()
    students_imputed = students.fillna({"Age":median_age})
    print(students_imputed.loc[:,"Age"])


def duplicate_handling():
    students = pd.DataFrame({
        "Name": ["Asha", "Rahul", "Priya", "Rahul", None, "Neha"],
        "Age": [21, 22, np.nan, 22, 20, 250],
        "Score": [85, 92, 78, 92, np.nan, 88],
        "City": ["Bengaluru", "Mumbai", "Delhi", "Mumbai", "Pune", " bengaluru "]
    })
    print(students.duplicated().sum())
    print(students[students.duplicated(keep=False)])
    students_deduplicated = students.drop_duplicates(keep="first")
    print(students_deduplicated)
    print(students.shape)
    print(students_deduplicated.shape)

def correcting_data():
    students = pd.DataFrame({
        "Name": ["Asha", "Rahul", "Priya", "Rahul", None, "Neha"],
        "Age": [21, 22, np.nan, 22, 20, 250],
        "Score": [85, 92, 78, 92, np.nan, 88],
        "City": ["Bengaluru", "Mumbai", "Delhi", "Mumbai", "Pune", " bengaluru "]
    })
    print(students["City"].unique())
    students["City"] = students["City"].str.strip().str.title()
    print(students["City"].unique())
    invalid_age = (students["Age"] < 0) | (students["Age"] > 100)
    print(students[invalid_age])

    print("="*60)
    students = pd.DataFrame({
        "Name": ["Asha", "Rahul", "Priya", "Rahul", None, "Neha"],
        "Age": [21, 22, np.nan, 22, 20, 250],
        "Score": [85, 92, 78, 92, np.nan, 88],
        "City": ["Bengaluru", "Mumbai", "Delhi", "Mumbai", "Pune", " bengaluru "]
    })
    print(students["City"].unique())
    students["City"] = students["City"].str.strip().str.title()
    print(students["City"].unique())

    Sales = pd.DataFrame({
        "Units":["5","12","unknown","3"]
    })
    Sales["Units"] = pd.to_numeric(Sales["Units"],errors="coerce")
    print(Sales["Units"])
    print(Sales["Units"].dtypes)
    invalid_age = (students["Age"] < 0 ) | (students["Age"] > 100)
    print(students[invalid_age])

    print("="*60)
    sales = pd.DataFrame({
        "Units": ["5", "12", "8", "3"]
    })
    print(sales.dtypes)
    sales["Units"] = sales["Units"].astype(int)
    print(sales, sales.dtypes)

    sales = pd.DataFrame({
        "Units": ["5", "12", "unknown", "3"]
    })
    sales["Units"] = pd.to_numeric(sales["Units"],errors="coerce")
    print(sales)

def outlier_data_validation():
    scores = pd.Series([65, 72, 75, 78, 80, 82, 85, 88, 92, 100, 150])
    q1 = scores.quantile(0.25)
    q3 = scores.quantile(0.75)
    iqr = q3 - q1
    lb = q1 - 1.5*iqr
    ub = q3 + 1.5*iqr

    outliers = scores[(scores < lb) | (scores > ub)]
    print("Q1:",q1)
    print("Q3:",q3)
    print("IQR:",iqr)
    print("Lower bound:",lb)
    print("Upper bound:",ub)
    print("Potential outliers:")
    print(outliers)
    
    scores_copy = scores.copy()
    error_scores = (scores_copy < 0) | (scores_copy > 100)
    print(scores_copy[error_scores])

    students = pd.DataFrame({
        "Name": ["Asha", "Rahul", "Priya", "Rahul", None, "Neha"],
        "Age": [21, 22, np.nan, 22, 20, 250],
        "Score": [85, 92, 78, 92, np.nan, 88],
        "City": ["Bengaluru", "Mumbai", "Delhi", "Mumbai", "Pune", " bengaluru "]
    })
    students_copy = students.copy()
    students_copy.loc[(students_copy["Age"] < 0) | (students_copy["Age"] > 100),"Age"] = np.nan
    print(students)
    print(students_copy)

def test1():
    sales = pd.DataFrame({
        "Customer": ["Asha", "Rahul", "Priya", "Rahul", None, "Neha", "Asha"],
        "Age": [25, 32, np.nan, 32, 41, 250, 25],
        "City": [
            "Bengaluru", "mumbai", "Delhi", "mumbai",
            "Pune", " Bengaluru ", "Bengaluru"
        ],
        "Units": ["2", "5", "unknown", "5", "3", "1", "2"],
        "Unit_Price": [500, 1200, 800, 1200, -100, 1500, 500],
        "Rating": [4, 5, 3, 5, np.nan, 6, 4]
    })
    print(sales)
    print(sales.dtypes)
    print("="*30 + "Task A" + "="*30)
    print(f"Missing values from each column\n{sales.isna().sum()}")
    print("Total missing values:",sales.isna().sum().sum())
    print(f"Duplicate rows\n{sales[sales.duplicated()]}")
    print("Unique cities:",sales["City"].unique())
    print(f"Customer with abnormal age:\n{sales[(sales["Age"] < 0) | (sales["Age"] > 100)]}")
    print(f"Units with abnormal price:\n{sales[(sales["Unit_Price"] < 0)]}")
    
    print("="*30 + "Task B" + "="*30)
    sales_perfect_customer_info = sales.dropna(subset=["Customer"])
    print(f"Removed entries with no customer info:\n{sales_perfect_customer_info}")
    print("Median Age:",sales["Age"].median())

    print("="*30 + "Task C" + "="*30)
    sales_duplicates = sales[sales.duplicated(keep=False)]
    print(f"Duplicate entries:\n{sales_duplicates}")
    sales_deduplicated = sales.drop_duplicates(keep="first")
    print(f"Deduplicated data:\n{sales_deduplicated}")

    print("="*30 + "Task D" + "="*30)
    sales_cleansed = sales.copy()
    sales_cleansed["City"] = sales_cleansed["City"].str.strip().str.title()
    sales_cleansed["Units"] = pd.to_numeric(sales_cleansed["Units"],errors="coerce")
    print(sales_cleansed)
    print("Unique cities after cleansing:",sales_cleansed["City"].unique())
    print("Dtype of Units:",sales_cleansed["Units"].dtypes)

    print("="*30 + "Task E" + "="*30)
    print(f"Age is below 0 or above 100:\n{sales[(sales["Age"] < 0) | (sales["Age"] > 100)]}")
    print(f"Unit prices zero or less:\n{sales[sales["Unit_Price"] <= 0]}")
    print(f"Rating below 1 or above 5:\n{sales[(sales["Rating"] < 1) | (sales["Rating"] > 5)]}")

    print("="*30 + "Task F" + "="*30)
    sales_cleaned = sales.copy()
    sales_original = sales.copy()
    sales_cleaned["City"] = sales_cleaned["City"].str.strip().str.title()
    sales_cleaned["Units"] = pd.to_numeric(sales_cleaned["Units"],errors="coerce")
    sales_cleaned.loc[(sales_cleaned["Age"] < 0) | (sales_cleaned["Age"] > 100),"Age"] = np.nan
    sales_cleaned.loc[(sales_cleaned["Unit_Price"] <= 0), "Unit_Price"] = np.nan
    sales_cleaned.loc[(sales_cleaned["Rating"] < 1) | (sales_cleaned["Rating"] > 5),"Rating"] = np.nan
    print(f"Cleansed data:\n{sales_cleaned}")
    print(f"Original data:\n{sales}")
    print(sales.equals(sales_original))


test1()