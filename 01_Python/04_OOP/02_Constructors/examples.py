# ============================================================
# PYTHON CONSTRUCTORS
# ============================================================

# Example 01: Basic initializer

class Employee:

    def __init__(self):
        print("Employee object initialized")

employee1 = Employee()


# Example 02: Initializer with one parameter

class Employee:

    def __init__(self, name):
        self.name = name

employee1 = Employee("Revanth")

print(employee1.name)


# Example 03: Multiple parameters

class Employee:

    def __init__(self, name, role):
        self.name = name
        self.role = role

employee1 = Employee("Revanth", "Data Engineer")

print(employee1.name)
print(employee1.role)


# Example 04: Default parameter

class Employee:

    def __init__(self, name, role="Data Engineer"):
        self.name = name
        self.role = role

employee1 = Employee("Rahul")

print(employee1.name)
print(employee1.role)


# Example 05: Multiple objects

class Employee:

    def __init__(self, name):
        self.name = name

employee1 = Employee("Rahul")
employee2 = Employee("Revanth")

print(employee1.name)
print(employee2.name)


# Example 06: Initializing numerical values

class Calculator:

    def __init__(self, number):
        self.number = number

    def square(self):
        return self.number ** 2

calculator = Calculator(5)

print(calculator.square())


# Example 07: Constructor validation

class Employee:

    def __init__(self, salary):
        if salary < 0:
            raise ValueError("Salary cannot be negative")

        self.salary = salary

employee = Employee(30000)

print(employee.salary)


# Example 08: Data pipeline configuration

class DataPipeline:

    def __init__(self, source, target, load_type="incremental"):
        self.source = source
        self.target = target
        self.load_type = load_type

    def display(self):
        print("Source:", self.source)
        print("Target:", self.target)
        print("Load:", self.load_type)

pipeline = DataPipeline("PostgreSQL", "Azure SQL")

pipeline.display()


# Example 09: Record processor

class RecordProcessor:

    def __init__(self, records):
        self.records = records

    def count(self):
        return len(self.records)

processor = RecordProcessor([101, 102, 103])

print(processor.count())


# Example 10: Batch configuration

class BatchProcessor:

    def __init__(self, batch_size=1000):
        if batch_size <= 0:
            raise ValueError("Batch size must be positive")

        self.batch_size = batch_size

    def display(self):
        print("Batch size:", self.batch_size)

processor = BatchProcessor(2000)

processor.display()


# Example 11: Initialize multiple attributes

class Customer:

    def __init__(self, customer_id, name, city):
        self.customer_id = customer_id
        self.name = name
        self.city = city

    def display(self):
        print(self.customer_id, self.name, self.city)

customer = Customer(101, "Rahul", "Chennai")

customer.display()


# Example 12: Initializer with a mutable data structure

class Pipeline:

    def __init__(self, tasks=None):
        if tasks is None:
            tasks = []

        self.tasks = tasks

pipeline1 = Pipeline()
pipeline2 = Pipeline()

pipeline1.tasks.append("Extract")

print(pipeline1.tasks)
print(pipeline2.tasks)
