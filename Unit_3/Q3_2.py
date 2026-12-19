# Name: Sagar Kumar
# Roll Number: RU-25-11239
# Unit: 3
# Question Number: 3.2


# Base class
class Employee:

    def __init__(self, emp_id, name, department):

        self.emp_id = emp_id
        self.name = name
        self.department = department

    def calculate_salary(self):

        return 0

    def display_details(self):

        print("\nEmployee ID:", self.emp_id)
        print("Name:", self.name)
        print("Department:", self.department)
        print("Salary:", self.calculate_salary())


# Full-time employee
class FullTimeEmployee(Employee):

    def __init__(self, emp_id, name, department, monthly_salary, bonus):

        super().__init__(emp_id, name, department)

        self.monthly_salary = monthly_salary
        self.bonus = bonus

    def calculate_salary(self):

        return self.monthly_salary + self.bonus


# Part-time employee
class PartTimeEmployee(Employee):

    def __init__(self, emp_id, name, department, hours, hourly_rate):

        super().__init__(emp_id, name, department)

        self.hours = hours
        self.hourly_rate = hourly_rate

    def calculate_salary(self):

        return self.hours * self.hourly_rate


# Intern employee
class Intern(Employee):

    def __init__(self, emp_id, name, department, stipend):

        super().__init__(emp_id, name, department)

        self.stipend = stipend

    def calculate_salary(self):

        return self.stipend


# Create employee objects
employees = [

    FullTimeEmployee(
        101, "Rahul", "Computer Science", 40000, 5000
    ),

    PartTimeEmployee(
        102, "Amit", "Mathematics", 80, 300
    ),

    Intern(
        103, "Priya", "IT Department", 10000
    )
]


# Display payroll report
print("\n========== UNIVERSITY PAYROLL REPORT ==========")

total_salary = 0

for employee in employees:

    employee.display_details()

    total_salary += employee.calculate_salary()


print("\n===============================================")
print("Total Employees:", len(employees))
print("Total Payroll:", total_salary)
print("===============================================")