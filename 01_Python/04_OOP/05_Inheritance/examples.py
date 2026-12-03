# ============================================================
# PYTHON INHERITANCE
# ============================================================

# Example 01: Single inheritance

class Employee:

    def display(self):
        print("Employee")

class DataEngineer(Employee):
    pass

employee = DataEngineer()

employee.display()


# Example 02: Child class with its own method

class Employee:

    def display(self):
        print("Employee")

class DataEngineer(Employee):

    def process_data(self):
        print("Processing data")

employee = DataEngineer()

employee.display()
employee.process_data()


# Example 03: Multilevel inheritance

class Company:

    def company_name(self):
        print("GainInsights")

class Employee(Company):

    def employee_name(self):
        print("Revanth")

class DataEngineer(Employee):

    def role(self):
        print("Data Engineer")

employee = DataEngineer()

employee.company_name()
employee.employee_name()
employee.role()


# Example 04: Hierarchical inheritance

class Employee:

    def display(self):
        print("Employee")

class DataEngineer(Employee):
    pass

class Analyst(Employee):
    pass

DataEngineer().display()
Analyst().display()


# Example 05: Multiple inheritance

class Database:

    def connect(self):
        print("Database connected")

class Logger:

    def log(self):
        print("Log created")

class Pipeline(Database, Logger):
    pass

pipeline = Pipeline()

pipeline.connect()
pipeline.log()


# Example 06: super() with initializer

class Employee:

    def __init__(self, name):
        self.name = name

class DataEngineer(Employee):

    def __init__(self, name, skill):
        super().__init__(name)
        self.skill = skill

employee = DataEngineer("Revanth", "PySpark")

print(employee.name)
print(employee.skill)


# Example 07: Method overriding

class Employee:

    def display(self):
        print("Employee")

class DataEngineer(Employee):

    def display(self):
        print("Data Engineer")

DataEngineer().display()


# Example 08: Calling parent method using super()

class Employee:

    def display(self):
        print("Employee details")

class DataEngineer(Employee):

    def display(self):
        super().display()
        print("Data Engineer details")

DataEngineer().display()


# Example 09: MRO

class A:
    pass

class B(A):
    pass

class C(B):
    pass

print(C.mro())


# Example 10: Data source inheritance

class DataSource:

    def connect(self):
        print("Connecting to data source")

class PostgreSQLSource(DataSource):

    def extract(self):
        print("Extracting PostgreSQL data")

source = PostgreSQLSource()

source.connect()
source.extract()


# Example 11: Pipeline processor inheritance

class BaseProcessor:

    def count_records(self, records):
        return len(records)

class SalesProcessor(BaseProcessor):

    def calculate_sales(self, records):
        return sum(records)

processor = SalesProcessor()

print(processor.count_records([1, 2, 3]))
print(processor.calculate_sales([1000, 2000, 3000]))


# Example 12: Composition

class Logger:

    def log(self, message):
        print("LOG:", message)

class Pipeline:

    def __init__(self):
        self.logger = Logger()

    def run(self):
        self.logger.log("Pipeline started")

pipeline = Pipeline()

pipeline.run()
