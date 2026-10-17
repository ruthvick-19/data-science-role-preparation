import pandas as pd
import numpy as np

def using_series():
    scores = pd.Series([65, 85, 72, 92])
    print(scores)
    print(scores.loc[1])
    print(scores.describe())

def using_dataframe():
    df = pd.DataFrame({
        "Student": ["Asha", "Rahul", "Priya", "Arjun"],
        "Hours": [2, 5, 3, 7],
        "Score": [65, 85, 72, 92]
    })

    print(df)
    print(df.loc[1,"Score"])
    print(df.shape)

    students = [
        {"Name": "Asha", "Hours": 2, "Score": 65},
        {"Name": "Rahul", "Hours": 5, "Score": 85},
        {"Name": "Priya", "Hours": 3, "Score": 72}
    ]
    df = pd.DataFrame(students,index=["S001","S002","S003"])
    print(df)
    print(df.loc["S002"])
    hours = df["Hours"].to_numpy()
    print("hours shape:",hours.shape)
    score = df["Score"].to_numpy()
    print("score shape:",score.shape)
    data = df[["Hours","Score"]].to_numpy()
    print(data.shape)

def inspect_df():
    students = pd.DataFrame({
        "Name": ["Asha", "Rahul", "Priya", "Arjun", "Neha"],
        "Hours": [2, 5, 3, 7, 4],
        "Attendance": [75, 90, 80, 95, 85],
        "Score": [65, 85, 72, 92, 78]
    })
    print(students.head(3))
    print(students.tail(2))
    print(students.shape)
    print(students.size)
    print(students.dtypes)
    students.info()
    print(students.describe())


def row_col():
    students = pd.DataFrame({
        "Name": ["Asha", "Rahul", "Priya", "Arjun", "Neha"],
        "Hours": [2, 5, 3, 7, 4],
        "Attendance": [75, 90, 80, 95, 85],
        "Score": [65, 85, 72, 92, 78]
    }, index=["S001", "S002", "S003", "S004", "S005"])

    # selecting single column
    print(students["Score"])

    # selecting multiple columns -> returns DF
    print(students[["Name","Score"]])

    print(students.loc[["S002","S001"]])
    print(students.loc["S002":"S004","Hours":"Score"])

    print(students.loc[:,["Hours","Score"]])
    print("="*60)
    print(students.iloc[0])
    print("="*60)
    print(students["Name"])
    print(students[["Name","Score"]])
    print(students.loc["S003","Score"])
    print(students.iloc[2,3])
    print(students.loc["S002":"S004",["Name","Score"]])
    print(students.iloc[:3,:2])

def pd_filter():
    students = pd.DataFrame({
        "Name": ["Asha", "Rahul", "Priya", "Arjun", "Neha"],
        "Hours": [2, 5, 3, 7, 4],
        "Attendance": [75, 90, 80, 95, 85],
        "Score": [65, 85, 72, 92, 78]
    }, index=["S001", "S002", "S003", "S004", "S005"])
    high_scorers = students[students["Score"] > 80]
    print(high_scorers)

    ranked = students.sort_values(by="Score", ascending=False)
    print(ranked[["Name","Score"]])
    print(students.sort_values(by=["Attendance","Score"],ascending=[False,False]))
    print("="*60)
    print(students[students["Score"] >= 80])
    print(students[(students["Hours"] >= 4) & (students["Attendance"] >= 90)])
    print(students[(students["Score"] < 70) | (students["Attendance"] > 90)])
    print(students.sort_values(by = "Score",ascending=False)[["Name","Score"]])
    print(students.sort_values(by="Hours"))

def modifyinig_dataframes():
    students = pd.DataFrame({
        "Name": ["Asha", "Rahul", "Priya", "Arjun", "Neha"],
        "Hours": [2, 5, 3, 7, 4],
        "Attendance": [75, 90, 80, 95, 85],
        "Score": [65, 85, 72, 92, 78]
    }, index=["S001", "S002", "S003", "S004", "S005"])
    
    # Adding new column
    students["Result"]  = students["Score"].apply(
        lambda score: "Pass" if score >= 70 else "Fail"
    )
    print(students)
    students2 = pd.DataFrame({
        "Name": ["Asha", "Rahul", "Priya", "Arjun", "Neha"],
        "Hours": [2, 5, 3, 7, 4],
        "Attendance": [75, 90, 80, 95, 85],
        "Score": [65, 85, 72, 92, 78]
    }, index=["S001", "S002", "S003", "S004", "S005"])
    students2["Result"] = "Pass"
    students2.loc[students["Score"] < 70, "Result"] = "Fail"
    students2["Marks_to_100"] = 100-students2["Score"]
    print(students2)

    students2 = students2.drop(columns=["Marks_to_100"])
    students2 = students2.drop(index=["S005"])
    print(students2)
    print("="*60)
    students = pd.DataFrame({
        "Name": ["Asha", "Rahul", "Priya", "Arjun", "Neha"],
        "Hours": [2, 5, 3, 7, 4],
        "Attendance": [75, 90, 80, 95, 85],
        "Score": [65, 85, 72, 92, 78]
    }, index=["S001", "S002", "S003", "S004", "S005"])
    students["Result"] = "Pass"
    students.loc[students["Score"] < 70,"Result"] = "Fail"
    print(students)
    students["Marks_To_100"] = 100 - students["Score"]
    print(students)
    students.loc["S001","Hours"] = 3
    print(students)
    students = students.drop(columns=["Marks_To_100"])
    students = students.drop(index=["S005"])
    print(students)

def test():
    sales = pd.DataFrame({
        "Product": ["Laptop", "Phone", "Tablet", "Laptop", "Phone", "Tablet"],
        "Region": ["North", "South", "North", "South", "North", "South"],
        "Units": [5, 12, 8, 3, 10, 6],
        "Revenue": [2500, 6000, 2400, 1500, 5000, 1800]
    }, index=["T001", "T002", "T003", "T004", "T005", "T006"])
    print(sales.head(3))
    print(sales.describe())
    print(sales.loc[:,["Product","Revenue"]])
    print(sales.loc["T003","Revenue"])
    print(sales.loc[(sales["Region"] == "North") & (sales["Revenue"] > 2000)])
    print(sales.sort_values(by=["Revenue"],ascending=False).loc[:,["Product","Revenue"]])
    sales["Revenue_Per_Unit"] = sales["Revenue"]/sales["Units"]
    print(sales)
    sales = sales.drop(columns=["Region"])
    print(sales)

test()