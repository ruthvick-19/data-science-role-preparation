class Employee:
    company = "ABC Corp"
    def __init__(self,name,age,salary):
        self.name = name
        self.age = age
        self.salary = salary

    def calculate_annual_salary(self):
        return self.salary * 12

    def give_raise(self,percentage):
        self.salary *= (1 + percentage/100)


class Encapsulated_Employee:
    def __init__(self,name,age,salary):
        self.name = name
        self.age = age
        self.salary = salary

    @property
    def salary(self):
        return self._salary

    @salary.setter
    def salary(self,value):
        if value < 0:
            raise ValueError("Salary cannot be negative")
        self._salary = value

class Manager(Encapsulated_Employee):
    def __init__(self, name, age, salary, bonus):
        super().__init__(name, age, salary)
        self.bonus = bonus

    def calculate_total_compensation(self):
        return self.salary + self.bonus
        

if __name__ == "__main__":
    emp1 = Encapsulated_Employee("Y",32,40000)
    emp1.salary = 20000
    print(emp1.salary)
