def calculate_average_salary(salaries):
    print(__name__)
    return sum(salaries)/len(salaries)

def calculate_highest_salary(salaries):
    return max(salaries)

if __name__ == "__main__":
    salaries = [70000, 65000, 55000, 80000]
    print("Average:",calculate_average_salary(salaries))
    print("Highest:",calculate_highest_salary(salaries))


