def calculate_average_salary(salaries):
    return calculate_total_salary(salaries)/len(salaries)

def calculate_total_salary(salaries):
    return sum(salaries)

def calculate_highest_salary(salaries):
    return max(salaries)