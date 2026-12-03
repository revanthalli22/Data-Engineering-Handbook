# ============================================================
# PYTHON POLYMORPHISM
# ============================================================

# Example 01: Method overriding

class Employee:

    def role(self):
        print("Employee")

class DataEngineer(Employee):

    def role(self):
        print("Data Engineer")

DataEngineer().role()


# Example 02: Same method in different classes

class PostgreSQL:

    def extract(self):
        print("PostgreSQL extraction")

class MySQL:

    def extract(self):
        print("MySQL extraction")

sources = [PostgreSQL(), MySQL()]

for source in sources:
    source.extract()


# Example 03: Duck typing

class Database:

    def connect(self):
        print("Database connected")

class API:

    def connect(self):
        print("API connected")

def connect_source(source):
    source.connect()

connect_source(Database())
connect_source(API())


# Example 04: Different calculations

class Addition:

    def calculate(self, a, b):
        return a + b

class Multiplication:

    def calculate(self, a, b):
        return a * b

for calculator in [Addition(), Multiplication()]:
    print(calculator.calculate(10, 5))


# Example 05: Operator overloading

class Amount:

    def __init__(self, value):
        self.value = value

    def __add__(self, other):
        return Amount(self.value + other.value)

a = Amount(100)
b = Amount(200)

result = a + b

print(result.value)


# Example 06: Flexible arguments

class Calculator:

    def add(self, *args):
        return sum(args)

calculator = Calculator()

print(calculator.add(10))
print(calculator.add(10, 20, 30))


# Example 07: Default arguments

class Calculator:

    def add(self, a, b=0):
        return a + b

calculator = Calculator()

print(calculator.add(10))
print(calculator.add(10, 20))


# Example 08: Built-in polymorphism

print(len("Python"))
print(len([1, 2, 3]))
print(len({"id": 1, "name": "A"}))


# Example 09: Common extraction interface

class PostgreSQLSource:

    def extract(self):
        return [100, 200, 300]

class APISource:

    def extract(self):
        return [400, 500]

def process_source(source):
    records = source.extract()
    print("Record count:", len(records))

process_source(PostgreSQLSource())
process_source(APISource())


# Example 10: Different validation implementations

class CustomerValidator:

    def validate(self, record):
        return "customer_id" in record

class OrderValidator:

    def validate(self, record):
        return "order_id" in record

validators = [
    CustomerValidator(),
    OrderValidator()
]

records = [
    {"customer_id": 101},
    {"order_id": 501}
]

for validator, record in zip(validators, records):
    print(validator.validate(record))


# Example 11: Method overriding with super()

class BasePipeline:

    def run(self):
        print("Starting pipeline")

class SalesPipeline(BasePipeline):

    def run(self):
        super().run()
        print("Loading sales data")

SalesPipeline().run()
