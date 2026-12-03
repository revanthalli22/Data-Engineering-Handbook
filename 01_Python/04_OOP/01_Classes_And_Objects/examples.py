# ============================================================
# OOP - CLASSES AND OBJECTS
# ============================================================

# Example 01: Create a class

class Employee:
    pass

employee1 = Employee()

print(type(employee1))


# Example 02: Create multiple objects

class Employee:
    pass

employee1 = Employee()
employee2 = Employee()

print(employee1)
print(employee2)


# Example 03: Class attributes

class Employee:
    company = "GainInsights"
    department = "Data Engineering"

employee1 = Employee()

print(employee1.company)
print(employee1.department)


# Example 04: Instance attributes

class Employee:
    pass

employee1 = Employee()
employee2 = Employee()

employee1.name = "Rahul"
employee2.name = "Revanth"

print(employee1.name)
print(employee2.name)


# Example 05: Instance method

class Employee:

    def display(self):
        print("Employee details")

employee1 = Employee()
employee1.display()


# Example 06: Access instance attributes using self

class Employee:

    def display(self, name):
        print("Employee:", name)

employee1 = Employee()
employee1.display("Revanth")


# Example 07: Multiple methods

class Calculator:

    def add(self, a, b):
        return a + b

    def multiply(self, a, b):
        return a * b

calculator = Calculator()

print(calculator.add(10, 20))
print(calculator.multiply(10, 20))


# Example 08: Separate object data

class Employee:

    def set_name(self, name):
        self.name = name

    def display(self):
        print(self.name)

employee1 = Employee()
employee2 = Employee()

employee1.set_name("Rahul")
employee2.set_name("Revanth")

employee1.display()
employee2.display()


# Example 09: Class attribute shared by objects

class Company:
    company_name = "GainInsights"

employee1 = Company()
employee2 = Company()

print(employee1.company_name)
print(employee2.company_name)


# Example 10: Instance attribute shadows class attribute

class Employee:
    role = "Data Engineer"

employee1 = Employee()
employee2 = Employee()

employee1.role = "Senior Data Engineer"

print(employee1.role)
print(employee2.role)


# Example 11: Data pipeline class

class DataPipeline:

    def display(self, name, source, target):
        print("Pipeline:", name)
        print("Source:", source)
        print("Target:", target)

pipeline = DataPipeline()

pipeline.display("Sales_Load", "PostgreSQL", "Azure SQL")


# Example 12: Record processor

class RecordProcessor:

    def count_records(self, records):
        return len(records)

processor = RecordProcessor()

data = [101, 102, 103, 104]

print(processor.count_records(data))


# Example 13: Sales calculator

class SalesCalculator:

    def calculate_total(self, sales):
        return sum(sales)

calculator = SalesCalculator()

print(calculator.calculate_total([1000, 2000, 3000]))


# Example 14: Multiple employee objects

class Employee:

    def set_details(self, employee_id, name):
        self.employee_id = employee_id
        self.name = name

    def display(self):
        print(self.employee_id, self.name)

employee1 = Employee()
employee2 = Employee()

employee1.set_details(101, "Rahul")
employee2.set_details(102, "Revanth")

employee1.display()
employee2.display()
