def logical_fix():
    employees = [
        {"name": "Rahul", "salary": 70000},
        {"name": "Priya", "salary": 65000},
        {"name": "Amit", "salary": 55000},
        {"name": "Sneha", "salary": 80000},
        {"name": "Kiran", "salary": 60000}
    ]


    total_salary = 0
    total_employees = 0
    for employee in employees:
        total_salary += employee["salary"]
        total_employees +=1

    average_salary = total_salary / total_employees

    print("Total salary:", total_salary)
    print("Average salary:", average_salary)

def error_fix():
    employees = [
        {"name": "Rahul", "age": "28", "salary": "70000"},
        {"name": "Priya", "age": "31", "salary": "65000"},
        {"name": "Amit", "age": "twenty-five", "salary": "55000"},
        {"name": "Sneha", "age": "35", "salary": "80000"}
    ]


    total_salary = 0

    for employee in employees:
        try:
            age = int(employee["age"])
        except ValueError:
            print("Data not in proper format for",employee["name"])
        else:
            salary = float(employee["salary"])
            total_salary += salary

    print("Total salary:", total_salary)

employees = [
    {"name": "Rahul", "salary": 70000},
    {"name": "Priya", "salary": 65000},
    {"name": "Amit", "salary": 55000},
    {"name": "Sneha", "salary": 80000}
]

employees = [
    {"name": "Rahul", "age": "28", "salary": "70000"},
    {"name": "Priya", "age": "31", "salary": "65000"},
    {"name": "Amit", "age": "twenty-five", "salary": "55000"},
    {"name": "Sneha", "age": "35", "salary": "80000"},
    {"name": "Kiran", "age": "29", "salary": "60000"}
]

valid_employees = []
total_salary = 0

for employee in employees:
    try:
        age = int(employee["age"])
        salary = float(employee["salary"])

        valid_employees.append(employee)
        total_salary += salary

    except ValueError:
        print(f"Invalid employee: {employee['name']}")

average_salary = total_salary / len(employees)

high_earners = []

for employee in valid_employees:
    if float(employee["salary"]) > average_salary:
        high_earners.append(employee["name"])

print("Average salary:", average_salary)
print("High earners:", high_earners)