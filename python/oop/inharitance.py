class Employee:
    def __init__(self, id, name, email, desig, contact):
        self.id = id
        self.name = name
        self.email = email
        self.desig = desig
        self.contact = contact

    def displayinfo(self):
        print(f"Employee Id: {self.id}")
        print(f"Employee Name: {self.name}")
        print(f"Employee Email: {self.email}")
        print(f"Employee Designation: {self.desig}")
        print(f"Employee contact: {self.contact}")

class PermenentEmployee(Employee):
    def add(self, salary, hours):
        self.salary = salary
        self.hours = hours

    def display_hours(self):
        print(f"Permanent Employee Salary: {self.salary}")
        print(f"Permanent Employee hours: {self.hours}")

class PartTimeEmployee(Employee):
    def add(self, salary, hours):
        self.salary = salary
        self.hours = hours

    def display_hours(self):
        print(f"Part Time Employee Salary: {self.salary}")
        print(f"Part Time Employee hours: {self.hours}")

# Corrected Object Creation
# 1. Permanent Employee
emp1 = PermenentEmployee(1, "Anabia", "anabia@gmail.com", "Web Developer", "031235242")
emp1.add(60000, 40)
emp1.displayinfo()
emp1.display_hours()

print("-" * 20)

# 2. Part Time Employee (Fixed class name and call order)
emp2 = PartTimeEmployee(2, "Misbha", "Misbha123@gmail.com", "UI/UX", "039345672")
emp2.add(30000, 20) # Must call add() before display_hours()
emp2.displayinfo()
emp2.display_hours()
