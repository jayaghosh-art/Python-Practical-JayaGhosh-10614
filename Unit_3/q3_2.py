# Name: Jaya Ghosh
# Roll No: 10614
# Unit: 3
# Question: 3.2
# University Employee & Payroll System


class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return f"{self.emp_id:<6}{self.name:<14}{self.department:<12}"


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra_pct, da_pct, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra_pct = hra_pct
        self.da_pct = da_pct
        self.bonus = bonus

    def calculate_salary(self):
        hra = self.base_salary * self.hra_pct / 100
        da = self.base_salary * self.da_pct / 100
        return self.base_salary + hra + da + self.bonus

    def display_info(self):
        return super().display_info() + f"{'Full-Time':<12}"


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

    def display_info(self):
        return super().display_info() + f"{'Part-Time':<12}"


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_pct):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_pct = attendance_pct

    def calculate_salary(self):
        factor = self.attendance_pct / 100
        return self.base_salary * factor

    def display_info(self):
        return super().display_info() + f"{'Intern':<12}"


employees = [
    FullTimeEmployee(101, "Amit Roy", "Computer", 50000, 20, 10, 5000),
    FullTimeEmployee(102, "Sneha Das", "Physics", 60000, 20, 10, 8000),
    PartTimeEmployee(201, "Rahul Sen", "Maths", 500, 80),
    PartTimeEmployee(202, "Priya Paul", "English", 450, 60),
    Intern(301, "Jaya Ghosh", "Computer", 10000, 90),
    Intern(302, "Karan Das", "Chemistry", 8000, 75),
]

print("=" * 62)
print("        MONTHLY PAYROLL REPORT (Polymorphic)")
print("=" * 62)
print(f"{'ID':<6}{'Name':<14}{'Dept':<12}{'Type':<12}{'Salary (Rs.)':>14}")
print("-" * 62)

total = 0
for emp in employees:          # same call, different behaviour
    salary = emp.calculate_salary()
    total += salary
    print(f"{emp.display_info()}{salary:>14,.2f}")

print("-" * 62)
print(f"{'TOTAL EXPENDITURE':<44}{total:>14,.2f}")
print("=" * 62)