import employee_utils

salaries = [70000, 65000, 55000, 80000]

average = employee_utils.calculate_average_salary(salaries)
highest = employee_utils.calculate_highest_salary(salaries)

print("Average salary:", average)
print("Highest salary:", highest)