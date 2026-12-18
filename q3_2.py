 
# Question 3.2: University Employee & Payroll System

# Base Class
class Employee:

    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print("Employee ID:", self.emp_id)
        print("Name:", self.name)
        print("Department:", self.department)
        print("Monthly Salary:", self.calculate_salary())


# Full Time Employee
class FullTimeEmployee(Employee):

    def __init__(self, emp_id, name, department, base_salary,
                 hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus


# Part Time Employee
class PartTimeEmployee(Employee):

    def __init__(self, emp_id, name, department, hourly_rate,
                 hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked


# Intern Employee
class Intern(Employee):

    def __init__(self, emp_id, name, department, stipend,
                 attendance_factor):
        super().__init__(emp_id, name, department, 0)
        self.stipend = stipend
        self.attendance_factor = attendance_factor

    def calculate_salary(self):
        return self.stipend * self.attendance_factor


# Main Program
employees = []

while True:

    print("\n===== UNIVERSITY PAYROLL SYSTEM =====")
    print("1. Add Full Time Employee")
    print("2. Add Part Time Employee")
    print("3. Add Intern")
    print("4. Display Payroll Report")
    print("5. Exit")

    choice = input("Enter your choice: ")

    try:

        if choice == "1":
            emp_id = input("Enter Employee ID: ")
            name = input("Enter Name: ")
            department = input("Enter Department: ")

            salary = float(input("Enter Base Salary: "))
            hra = float(input("Enter HRA: "))
            da = float(input("Enter DA: "))
            bonus = float(input("Enter Bonus: "))

            if min(salary, hra, da, bonus) < 0:
                print("Salary components cannot be negative.")
                continue

            emp = FullTimeEmployee(
                emp_id, name, department,
                salary, hra, da, bonus
            )

            employees.append(emp)
            print("Full Time Employee Added Successfully.")

        elif choice == "2":
            emp_id = input("Enter Employee ID: ")
            name = input("Enter Name: ")
            department = input("Enter Department: ")

            rate = float(input("Enter Hourly Rate: "))
            hours = float(input("Enter Hours Worked: "))

            if rate < 0 or hours < 0:
                print("Rate and hours cannot be negative.")
                continue

            emp = PartTimeEmployee(
                emp_id, name, department, rate, hours
            )

            employees.append(emp)
            print("Part Time Employee Added Successfully.")

        elif choice == "3":
            emp_id = input("Enter Intern ID: ")
            name = input("Enter Name: ")
            department = input("Enter Department: ")

            stipend = float(input("Enter Fixed Stipend: "))
            attendance = float(input("Enter Attendance Factor (0 to 1): "))

            if stipend < 0 or not 0 <= attendance <= 1:
                print("Invalid stipend or attendance factor.")
                continue

            emp = Intern(
                emp_id, name, department, stipend, attendance
            )

            employees.append(emp)
            print("Intern Added Successfully.")

        elif choice == "4":

            print("\n===== MONTHLY PAYROLL REPORT =====")

            total = 0

            if len(employees) == 0:
                print("No employees found.")

            for emp in employees:
                emp.display_info()
                total += emp.calculate_salary()
                print("-------------------------")

            print("Total Monthly Expenditure: Rs.", total)

        elif choice == "5":
            print("Payroll System Closed.")
            break

        else:
            print("Invalid choice.")

    except ValueError:
        print("Please enter valid numeric values.") 
