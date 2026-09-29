string = "hello"

print(string.find('w'))
new_String = string.replace("h","w")
print(string, new_String)

departments = [
    " Data Science ",
    "DATA SCIENCE",
    "data science",
    "  Data  Science  "
]
for i in range(len(departments)):
    departments[i] = departments[i].strip().lower().replace(" ","_")

String = "  Data  Science  "
String = "_".join(String.strip().lower().split())
print(String)

employees = [
    {"name": "Kita", "department": "  DATA SCIENCE  "},
    {"name": "Rahul", "department": "Machine  Learning"},
    {"name": "Priya", "department": "  Data Engineering "}
]

for employee in employees:
    employee["department"] = "_".join(employee.get("department","").strip().lower().split())
print(employees)

departments = [
    "  Data Science ",
    "DATA   SCIENCE",
    "machine learning  ",
    "  MACHINE LEARNING",
    "Data  Engineering"
]
for i in range(len(departments)):
    departments[i] = departments[i].strip().lower().replace(" ","_")
print(departments)

a = "hello world"
print(a.find("hel"))
