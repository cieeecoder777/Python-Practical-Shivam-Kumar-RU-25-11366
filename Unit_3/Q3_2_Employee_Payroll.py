# Name: Shivam Kumar
# Roll Number: RU-25-11366
# Unit: 3
# Question Number: 3.2

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print(self.emp_id, self.name, self.department, self.calculate_salary())

class FullTimeEmployee(Employee):
    def __init__(self, *args, hra, da, bonus):
        super().__init__(*args)
        self.hra, self.da, self.bonus = hra, da, bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus

class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, rate, hours):
        super().__init__(emp_id, name, department, 0)
        self.rate, self.hours = rate, hours

    def calculate_salary(self):
        return self.rate * self.hours

class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance):
        super().__init__(emp_id, name, department, 0)
        self.stipend, self.attendance = stipend, attendance

    def calculate_salary(self):
        return self.stipend * self.attendance / 100

staff = [
    FullTimeEmployee(101, "Aman", "IT", 30000, hra=5000, da=3000, bonus=2000),
    PartTimeEmployee(102, "Riya", "HR", 500, 40),
    Intern(103, "Karan", "IT", 10000, 90)
]

total = 0
print("MONTHLY PAYROLL")
for employee in staff:
    employee.display_info()
    total += employee.calculate_salary()
print("Total expenditure:", total)
