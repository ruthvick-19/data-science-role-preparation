import csv
import json

def cleanse_data(employee):
    try:
        cleansed_data = {
            "name": employee["name"].strip(),
            "department": employee["department"].strip().lower(),
            "age": int(employee["age"]),
            "salary": float(employee["salary"])
        }
    except ValueError:
        return None
    return cleansed_data

def update_department_summary(department_summary,employee):
    department = employee["department"]
    if department not in department_summary:
        department_summary[department] = new_department_summary()
    department_summary[department]["count"] += 1
    department_summary[department]["total_salary"] += employee["salary"]

def new_department_summary():
    return {
        "count": 0,
        "total_salary": 0.0,
        "average_salary": 0.0
    }

def update_young_high_earners(young_high_earners, employee):
    if employee["age"] < 30 and employee["salary"] > 60000:
        young_high_earners.append(employee["name"])

if __name__=="__main__":
    report = {
        "total_records": 0,
        "valid_records": 0,
        "invalid_records": 0,
        "average_salary": 0.0,
        "highest_paid_employee": "",
        "highest_salary":0.0,
        "department_summary":{},
        "young_high_earners":[]
    }
    with open("data/employees_project.csv","r") as r_file, open("data/employee_analysis.json","w") as w_file:
        employees = csv.DictReader(r_file)
        department_summary = report["department_summary"]
        young_high_earners = report["young_high_earners"]
        for employee in employees:
            report["total_records"] += 1
            cleansed_data = cleanse_data(employee)
            if cleansed_data is None:
                report["invalid_records"] += 1
            else:
                report["valid_records"] += 1
                update_department_summary(department_summary, cleansed_data)
                update_young_high_earners(young_high_earners, cleansed_data)
                if cleansed_data["salary"] > report["highest_salary"]:
                    report["highest_paid_employee"] = cleansed_data["name"]
                    report["highest_salary"] = cleansed_data["salary"]
        total_salary = 0.0
        for department in department_summary:
            total_salary += department_summary[department]["total_salary"]
            if department_summary[department]["count"] > 0:
                department_summary[department]["average_salary"] = round(department_summary[department]["total_salary"]/department_summary[department]["count"],2)
        if report["valid_records"] > 0:
            report["average_salary"] = round(total_salary/report["valid_records"],2)
        json.dump(report,w_file,indent=4)
        

