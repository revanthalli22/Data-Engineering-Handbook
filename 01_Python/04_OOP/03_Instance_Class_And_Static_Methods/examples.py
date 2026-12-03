# ============================================================
# INSTANCE, CLASS AND STATIC METHODS
# ============================================================

# Example 01: Instance method

class Employee:

    def __init__(self, name):
        self.name = name

    def display(self):
        print(self.name)

employee = Employee("Revanth")
employee.display()


# Example 02: Class method

class Employee:

    company = "GainInsights"

    @classmethod
    def display_company(cls):
        print(cls.company)

Employee.display_company()


# Example 03: Change class attribute

class Employee:

    company = "Company A"

    @classmethod
    def change_company(cls, name):
        cls.company = name

Employee.change_company("Company B")

print(Employee.company)


# Example 04: Static method

class Calculator:

    @staticmethod
    def add(a, b):
        return a + b

print(Calculator.add(10, 20))


# Example 05: All three method types

class Employee:

    company = "GainInsights"

    def __init__(self, name):
        self.name = name

    def display_name(self):
        print(self.name)

    @classmethod
    def display_company(cls):
        print(cls.company)

    @staticmethod
    def welcome():
        print("Welcome")

employee = Employee("Revanth")

employee.display_name()
Employee.display_company()
Employee.welcome()


# Example 06: Alternative constructor

class Employee:

    def __init__(self, name):
        self.name = name

    @classmethod
    def from_record(cls, record):
        return cls(record["name"])

employee = Employee.from_record({"name": "Rahul"})

print(employee.name)


# Example 07: Static validation method

class Validator:

    @staticmethod
    def is_valid_id(value):
        return value is not None and value > 0

print(Validator.is_valid_id(101))
print(Validator.is_valid_id(-1))


# Example 08: Class-level configuration

class Pipeline:

    batch_size = 1000

    @classmethod
    def update_batch_size(cls, size):
        cls.batch_size = size

Pipeline.update_batch_size(5000)

print(Pipeline.batch_size)


# Example 09: Instance-specific source

class Pipeline:

    def __init__(self, source):
        self.source = source

    def display_source(self):
        print(self.source)

pipeline1 = Pipeline("PostgreSQL")
pipeline2 = Pipeline("MySQL")

pipeline1.display_source()
pipeline2.display_source()


# Example 10: Data Engineering configuration

class PipelineConfig:

    default_batch_size = 1000

    def __init__(self, source, target):
        self.source = source
        self.target = target

    def display(self):
        print(self.source, self.target)

    @classmethod
    def set_batch_size(cls, size):
        if size <= 0:
            raise ValueError("Batch size must be positive")

        cls.default_batch_size = size

    @staticmethod
    def validate_source(source):
        return source in ["PostgreSQL", "MySQL", "SQL Server"]

config = PipelineConfig("PostgreSQL", "Azure SQL")

config.display()

PipelineConfig.set_batch_size(2000)

print(PipelineConfig.default_batch_size)
print(PipelineConfig.validate_source("PostgreSQL"))
