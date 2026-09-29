class Address:
    def __init__(self,city,state):
        self.city = city
        self.state = state

    def get_full_address(self):
        return f"{self.city}, {self.state}"

    
class Employee:
    def __init__(self,name,salary,address):
        self.name = name
        self.salary = salary
        self.address = address

    def calculate_annual_salary(self):
        return self.salary * 12

    def display_details(self):
        print("Name:", self.name)
        print("Salary:", self.salary)
        print("Annual salary:", self.calculate_annual_salary())
        print("Address:", self.address.get_full_address())

    def calculate_bonus(self):
        return self.salary * 0.05


class Manager(Employee):
    def __init__(self, name, salary, address, bonus):
        super().__init__(name, salary, address)
        self.bonus = bonus

    def display_details(self):
        super().display_details()
        print("Total Compensation:", self.calculate_total_compensation())

    def calculate_total_compensation(self):
        return self.calculate_annual_salary() + self.bonus

    def calculate_bonus(self):
        return self.salary * 0.10


if __name__=="__main__":
    address = Address("Bengaluru","Karnataka")
    manager = Manager("Rahul",100000,address,20000)
    manager.display_details()