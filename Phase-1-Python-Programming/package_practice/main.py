from employees import calculate_average_salary
from employees import validate_age

salaries = [70000, 65000, 55000, 80000]
average_salary = calculate_average_salary(salaries)
print("Average Salary:", average_salary)

print("Age 25 valid:", validate_age(25))
print("Age 16 valid:", validate_age(16))