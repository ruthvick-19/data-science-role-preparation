from pathlib import Path
import csv
import json

def read_mode(file_name):
    with open(file_name,"r") as file:
        data = file.read()
        print(data)


def read_each_line(file_name):
    with open(file_name,"r") as file:
        for line in file:
            name,age,salary = line.strip().split(",")
            age = int(age)
            salary = float(salary)
            print(name, age, salary)

def write_file(read_file_name,write_file_name):
    with open(read_file_name,"r") as r_file, open(write_file_name,"w") as w_file:
        w_file.write("Employee Summary\n")
        for line in r_file:
            name,age,salary = line.strip().split(",")
            age = int(age)
            salary = float(salary)
            w_file.write(f"{name} - {age} - {salary}\n")

def append_file(append_file_name,name,age,salary):
    with open(append_file_name,"a") as a_file:
        age = int(age)
        salary = float(salary)
        a_file.write(f"{name} - {age} - {salary}\n")



def create_folder():
    data_folder = Path("data")
    data_folder.mkdir(exist_ok=True)


def read_employees(file_path):
    if file_path.is_file():
        with open(file_path,"r") as file:
            data = file.read()
            print(data)
    else:
        print("File not found")


def read_csv():
    with open("data/employees.csv","r") as file:
        reader = csv.reader(file)
        header = next(reader)
        print("Header:",header)
        for row in reader:
            print(row)


def read_csv_as_dictionaries():
    with open("data/employees.csv","r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            print(f"{row['name']} is {row['age']} years old and earns {row['salary']}")


def test1():
    with open("data/employees.csv","r") as file:
        employees = csv.DictReader(file)
        total_employees = 0
        total_salaries = 0
        for employee in employees:
            total_salaries += float(employee["salary"])
            total_employees +=1
        avg_salary = total_salaries/total_employees
        print(avg_salary)


def write_csv_as_dicts():
    with open("data/employees.csv","r") as r_file:
        employees = csv.DictReader(r_file)
        total_employees = 0
        total_salaries = 0
        for employee in employees:
            total_salaries += float(employee["salary"])
            total_employees +=1
        avg_salary = total_salaries/total_employees
    with open("data/employees.csv","r") as r_file, open("data/high_earners.csv","w",newline="") as w_file:
        employees = csv.DictReader(r_file)
        writer = csv.DictWriter(w_file,fieldnames=employees.fieldnames)
        writer.writeheader()
        for employee in employees:
            if float(employee["salary"]) > avg_salary:
                writer.writerow(employee)

def read_json():
    with open("data/employees.json","r") as file:
        employees = json.load(file)
    for employee in employees:
        name = employee["name"]
        age = employee["age"]
        salary = employee["salary"]
        print(f"{name} - {age} - {salary}")


def test2():
    with open("data/employees.json","r") as file:
        employees = json.load(file)
    total_employees = len(employees)
    total_salary = 0
    for employee in employees:
        total_salary += employee["salary"]
    print("Total employees:", total_employees)
    print("Total salary:", total_salary)
    print("Average salary:", total_salary/total_employees)

def write_json():
    with open("data/employees.json","r") as r_file:
        employees = json.load(r_file)
    avg_salary = calc_avg_salary(employees)
    high_earners_list = list(filter(lambda employee: employee["salary"] > avg_salary, employees))
    with open("data/high_earners.json","w") as w_file:
        json.dump(high_earners_list,w_file,indent=4)


def calc_avg_salary(employees):
    return sum([employee["salary"] for employee in employees])/len(employees)


def main_test():
    report = {
            "total_records": 0,
            "valid_records": 0,
            "invalid_records": 0,
            "average_salary": 0.0
        }
    with open("data/employees_messy.csv","r") as r_file:
        total_salary = 0.0
        employees = csv.DictReader(r_file)
        for employee in employees:
            try:
                _ = int(employee["age"])
                salary = float(employee["salary"])
            except ValueError:
                report["invalid_records"] += 1
                print(f"Invalid record for {employee['name']}")
            else:
                report["valid_records"] += 1
                total_salary += salary
            finally:
                report["total_records"] +=1
    if report["valid_records"] > 0:
        report["average_salary"] = round(total_salary/report["valid_records"],2)
    
    with open("data/employee_report.json","w") as w_file:
        json.dump(report,w_file,indent=4)

read_file_name="employees.txt"
write_file_name = "summary.txt"
file_path = Path("data") / "employees.txt"
main_test()



