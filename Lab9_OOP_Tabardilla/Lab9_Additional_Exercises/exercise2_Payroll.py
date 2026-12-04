class Employee:
    def __init__(self, name, hourly_rate, hours_worked):
        self.name = name
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        regular_hours = min(self.hours_worked, 160)
        overtime_hours = max(self.hours_worked - 160, 0)

        base_salary = regular_hours * self.hourly_rate
        overtime_pay = overtime_hours * self.hourly_rate * 1.5

        total_salary = base_salary + overtime_pay

        return base_salary, overtime_pay, total_salary

    def display_payroll(self):
        base, overtime, total = self.calculate_salary()

        print("\n--- EMPLOYEE PAYROLL ---")
        print("Employee Name:", self.name)
        print("Hours Worked:", self.hours_worked)
        print(f"Base Salary: PHP {base:.2f}")
        print(f"Overtime Pay: PHP {overtime:.2f}")
        print(f"Total Salary: PHP {total:.2f}")


employees = []

try:
    number = int(input("Enter number of employees: "))

    for i in range(number):
        print(f"\nEmployee {i + 1}")

        name = input("Enter employee name: ")
        wage = float(input("Enter hourly wage: "))
        hours = float(input("Enter hours worked: "))

        if not name.strip() or wage < 0 or hours < 0:
            print("Invalid employee information!")
            continue

        employee = Employee(name, wage, hours)
        employees.append(employee)

    for employee in employees:
        employee.display_payroll()

except ValueError:
    print("Invalid input! Please enter numbers correctly.")