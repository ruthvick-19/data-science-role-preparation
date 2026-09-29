def problem1():
    employees = [
        {"name": "Rahul", "age": 28, "salary": 70000},
        {"name": "Priya", "age": 31, "salary": 65000},
        {"name": "Amit", "age": 25, "salary": 55000},
        {"name": "Sneha", "age": 35, "salary": 80000},
        {"name": "Kiran", "age": 29, "salary": 60000}
    ]

    high_earners = []
    for employee in employees:
        try:
            salary = employee["salary"]
        except (KeyError):
            print("Invalid Data for", employee["name"])
        else:
            if salary > 60000:
                high_earners.append(employee["name"])
    print(high_earners)

def problem2():
    employees = [
        {"name": "Rahul", "age": 28, "salary": 70000},
        {"name": "Priya", "age": 31, "salary": 65000},
        {"name": "Amit", "age": 25, "salary": 55000},
        {"name": "Sneha", "age": 35, "salary": 80000},
        {"name": "Kiran", "age": 29, "salary": 60000}
    ]
    total_salary = 0
    for employee in employees:
        total_salary += employee["salary"]
    average_salary = total_salary/len(employees)
    print("Total salary",total_salary)
    print("Average salary:",average_salary)

def problem3():
    employees = [
        {"name": "Rahul", "age": 28, "salary": 70000},
        {"name": "Priya", "age": 31, "salary": 65000},
        {"name": "Amit", "age": 25, "salary": 55000},
        {"name": "Sneha", "age": 35, "salary": 80000},
        {"name": "Kiran", "age": 29, "salary": 60000}
    ]

    total_high_earners_salary = 0
    total_high_earners = 0
    for employee in employees:
        salary = employee["salary"]
        if salary > 60000:
            total_high_earners += 1
            total_high_earners_salary += salary
    average_high_earners_salary = 0.0
    if total_high_earners > 0:
        average_high_earners_salary = round(total_high_earners_salary/total_high_earners,2)
    print("High earner average salary:",average_high_earners_salary)


def problem4():
    employees = [
        {"name": "Rahul", "age": "28", "salary": "70000"},
        {"name": "Priya", "age": "31", "salary": "65000"},
        {"name": "Amit", "age": "twenty-five", "salary": "55000"},
        {"name": "Sneha", "age": "35", "salary": "80000"},
        {"name": "Kiran", "age": "29", "salary": "N/A"}
    ]
    valid_employee_count = 0
    total_salary_valid = 0
    for employee in employees:
        try:
            age = int(employee["age"])
            salary = float(employee["salary"])
        except ValueError:
            print("Invalid Employee:", employee["name"])
        else:
            total_salary_valid += salary
            valid_employee_count +=1

    average_salary_valid = 0.0
    if valid_employee_count>0:
        average_salary_valid = round(total_salary_valid/valid_employee_count,2)
    print("Average salary for valid employees:",average_salary_valid)
    

def problem5(employees= [
    {"name": "Rahul", "age": "28", "salary": "70000"},
    {"name": "Priya", "age": "31", "salary": "65000"},
    {"name": "Amit", "age": "twenty-five", "salary": "55000"},
    {"name": "Sneha", "age": "35", "salary": "80000"},
    {"name": "Kiran", "age": "29", "salary": "N/A"},
    {"name": "Anita", "age": "26", "salary": "72000"}
]):
    record = {
        "total_records": 0,
        "valid_records": 0,
        "invalid_records": 0,
        "average_salary": 0.0,
        "highest_salary": 0.0,
        "highest_paid_employee":""
    }
    total_salary = 0.0
    for employee in employees:
        try:
            name = employee["name"]
            age = int(employee["age"])
            salary = float(employee["salary"])
        except ValueError:
            record["invalid_records"] += 1
        else:
            record["valid_records"] += 1
            total_salary += salary
            if salary > record["highest_salary"]:
                record["highest_salary"] = salary
                record["highest_paid_employee"] = name
        finally:
            record["total_records"] += 1
    if record["valid_records"] > 0:
        record["average_salary"] = total_salary/record["valid_records"]
    return record


def problem6(employees = [
    {"name": "Rahul", "department": "Data Science", "salary": 70000},
    {"name": "Priya", "department": "Data Science", "salary": 65000},
    {"name": "Amit", "department": "Engineering", "salary": 80000},
    {"name": "Sneha", "department": "Engineering", "salary": 75000},
    {"name": "Kiran", "department": "HR", "salary": 55000},
    {"name": "Anita", "department": "HR", "salary": 60000}
]):
    report = {}
    for employee in employees:
        if employee["department"] not in report:
            report[employee["department"]] = basic_summary()
        report[employee["department"]]["count"] += 1
        report[employee["department"]]["total_salary"] += employee["salary"]
    for department in report.keys():
        report[department]["average_salary"]= report[department]["total_salary"]/report[department]["count"]
    return report
        
def basic_summary():
    return {
        "count": 0,
        "total_salary": 0,
        "average_salary": 0.0
    }


def problem7(employees = [
    {"name": "Rahul", "department": "Data Science", "salary": 70000},
    {"name": "Priya", "department": "Data Science", "salary": 65000},
    {"name": "Amit", "department": "Engineering", "salary": 80000},
    {"name": "Sneha", "department": "Engineering", "salary": 75000},
    {"name": "Kiran", "department": "HR", "salary": 55000},
    {"name": "Anita", "department": "HR", "salary": 60000}
]):
    report = {}
    for employee in employees:
        if employee["department"] not in report:
            report[employee["department"]] = []
        if employee["salary"] > 70000:
            report[employee["department"]].append(employee["name"])
    return report    

def problem8(employees = [
    {"name": " Rahul ", "department": "Data Science", "salary": "70000"},
    {"name": "Priya", "department": "data science", "salary": "65000"},
    {"name": "Amit", "department": "Engineering", "salary": "N/A"},
    {"name": " Sneha ", "department": "ENGINEERING", "salary": "80000"},
    {"name": "Kiran", "department": "HR", "salary": "60000"},
    {"name": "Anita", "department": "hr", "salary": "58000"}
]):
    report = {}
    invalid_employee_count = 0
    for employee in employees:
        name = employee["name"].strip()
        department = employee["department"].strip().lower()
        try:
            salary = float(employee["salary"])
        except ValueError:
            invalid_employee_count += 1
        else:
            if department not in report:
                report[department] = basic_summary()
            report[department]["count"] += 1
            report[department]["total_salary"] += salary
    for department in report:
        report[department]["average_salary"]= report[department]["total_salary"]/report[department]["count"]
    report["invalid_records"] = invalid_employee_count
    return report


def problem9(employees = [
    {"name": " Rahul ", "department": "Data Science", "salary": "70000"},
    {"name": "Priya", "department": "data science", "salary": "65000"},
    {"name": "Amit", "department": "Engineering", "salary": "80000"},
    {"name": " Sneha ", "department": "ENGINEERING", "salary": "80000"},
    {"name": "Kiran", "department": "HR", "salary": "60000"},
    {"name": "Anita", "department": "hr", "salary": "58000"}
]):
    record = {
        "total_records": 0,
        "average_salary": 0.0,
        "highest_salary": 0.0,
        "highest_paid_employee":"",
        "department_average" :{}
    }
    department_details = {}
    total_salary = 0.0
    for employee in employees:
        name = employee["name"].strip()
        department = employee["department"].strip().lower()
        salary = float(employee["salary"])
        total_salary += salary
        if salary > record["highest_salary"]:
            record["highest_salary"] = salary
            record["highest_paid_employee"] = name
        record["total_records"] += 1
        if department not in department_details:
            department_details[department] = [0.0, 0]
        department_details[department][0] += salary
        department_details[department][1] += 1
    for department in department_details:
        record["department_average"][department] = round(department_details[department][0]/department_details[department][1],2)
    record["average_salary"] = round(total_salary/record["total_records"],2)
    return record


def problem10(employees = [
        {"name": "Rahul", "department": "Data Science", "age": 28, "salary": 70000},
        {"name": "Priya", "department": "Data Science", "age": 31, "salary": 65000},
        {"name": "Amit", "department": "Engineering", "age": 25, "salary": 80000},
        {"name": "Sneha", "department": "Engineering", "age": 35, "salary": 80000},
        {"name": "Kiran", "department": "HR", "age": 29, "salary": 60000},
        {"name": "Anita", "department": "HR", "age": 26, "salary": 58000}
    ]):
    report = {
        "count":0,
        "employees":[],
        "average_salary":0.0
    }
    total_salary=0
    for employee in employees:
        name = employee["name"]
        age = employee["age"]
        salary = employee["salary"]
        if age < 30 and salary > 60000:
            report["employees"].append(name)
            report["count"] += 1
            total_salary +=salary
    if report["count"] > 0:
        report["average_salary"] = round(total_salary / report["count"], 2)
    return report


def problem11(employees = [
        {
            "name": " Rahul ",
            "department": "Data Science",
            "age": "28",
            "salary": "70000"
        },
        {
            "name": "Priya",
            "department": "data science",
            "age": "31",
            "salary": "65000"
        },
        {
            "name": "Amit",
            "department": "Engineering",
            "age": "twenty-five",
            "salary": "80000"
        },
        {
            "name": " Sneha ",
            "department": "ENGINEERING",
            "age": "35",
            "salary": "80000"
        },
        {
            "name": "Kiran",
            "department": "HR",
            "age": "29",
            "salary": "N/A"
        },
        {
            "name": "Anita",
            "department": "hr",
            "age": "26",
            "salary": "58000"
        }
    ]):
    report = {
        "total_records": 0,
        "valid_records": 0,
        "invalid_records": 0,
        "average_salary": 0.0,
        "highest_paid_employee":"",
        "department_summary": {},
        "young_high_earners": []
    }
    department_summary = report["department_summary"]
    young_high_earners = report["young_high_earners"]
    highest_salary = 0.0
    for employee in employees:
        report["total_records"] += 1
        cleansed_employee = cleanData(employee)
        if cleansed_employee is None:
            report["invalid_records"] += 1
        else:
            report["valid_records"] += 1
            update_department_summary(department_summary, cleansed_employee)
            update_young_high_earners(young_high_earners, cleansed_employee)
            if cleansed_employee["salary"] > highest_salary:
                highest_salary = cleansed_employee["salary"]
                report["highest_paid_employee"] = cleansed_employee["name"]
    total_salary = 0.0
    for department in department_summary:
        total_salary += department_summary[department]["total_salary"]
        department_summary[department]["average_salary"] = round(department_summary[department]["total_salary"]/department_summary[department]["count"],2)
    report["average_salary"] = round(total_salary / report["valid_records"],2)
    return report


def update_department_summary(department_summary, employee):
    department = employee["department"]
    salary = employee["salary"]
    if department not in department_summary:
        department_summary[department] = new_department_summary()
    department_summary[department]["count"] += 1
    department_summary[department]["total_salary"] += salary

def update_young_high_earners(young_high_earners, employee):
    age = employee["age"]
    salary = employee["salary"]
    if age < 30 and salary > 60000:
        young_high_earners.append(employee["name"])


def new_department_summary():
    return {
        "count": 0,
        "total_salary": 0.0,
        "average_salary":0.0
    }

def cleanData(employee):
    try:
        cleansed = {
            "name": employee["name"].strip(),
            "department":employee["department"].strip().lower(),
            "age": int(employee["age"]),
            "salary": float(employee["salary"])
        }
    except ValueError:
        return None
    return cleansed

print(problem11(employees = [
    {
        "name": " Rahul ",
        "department": "Data Science",
        "age": "28",
        "salary": "70000"
    },
    {
        "name": "Priya",
        "department": "data science",
        "age": "31",
        "salary": "65000"
    },
    {
        "name": "Amit",
        "department": "Engineering",
        "age": "twenty-five",
        "salary": "80000"
    },
    {
        "name": " Sneha ",
        "department": "ENGINEERING",
        "age": "35",
        "salary": "80000"
    },
    {
        "name": "Kiran",
        "department": "HR",
        "age": "29",
        "salary": "N/A"
    },
    {
        "name": "Anita",
        "department": "hr",
        "age": "26",
        "salary": "58000"
    }
]))