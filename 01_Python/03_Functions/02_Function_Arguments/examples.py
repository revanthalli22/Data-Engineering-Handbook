# ============================================================
# FUNCTION ARGUMENTS
# ============================================================

# Example 01: Positional arguments

def employee(name, role):
    print(name, role)

employee("Revanth", "Data Engineer")


# Example 02: Changing positional order

def display(first, second):
    print(first)
    print(second)

display("Python", "SQL")


# Example 03: Keyword arguments

def employee_details(name, role):
    print(name, role)

employee_details(role="Data Engineer", name="Revanth")


# Example 04: Default argument

def greet(name="Guest"):
    print("Hello", name)

greet()
greet("Revanth")


# Example 05: Multiple default arguments

def employee(name, role="Data Engineer", city="Chennai"):
    print(name, role, city)

employee("Revanth")


# Example 06: Override a default argument

employee("Revanth", "Azure Data Engineer", "Hyderabad")


# Example 07: Required and optional arguments

def calculate_salary(name, salary, bonus=5000):
    return salary + bonus

print(calculate_salary("Rahul", 30000))


# Example 08: Positional and keyword arguments

def order(order_id, amount, status):
    print(order_id, amount, status)

order("O101", 5000, status="SUCCESS")


# Example 09: Keyword arguments in different order

def connect(server, database, port):
    print(server, database, port)

connect(database="SalesDB", port=5432, server="localhost")


# Example 10: Default argument with calculation

def calculate_tax(amount, tax_rate=10):
    return amount * tax_rate / 100

print(calculate_tax(1000))
print(calculate_tax(1000, 18))


# Example 11: Default load mode

def load_data(source, target, mode="incremental"):
    print(source, target, mode)

load_data("PostgreSQL", "Azure SQL")


# Example 12: Override load mode

load_data("PostgreSQL", "Azure SQL", mode="full")


# Example 13: Default batch size

def process_records(records, batch_size=1000):
    print("Records:", len(records))
    print("Batch size:", batch_size)

process_records([1, 2, 3, 4])


# Example 14: Safe mutable default

def add_record(record, records=None):
    if records is None:
        records = []

    records.append(record)
    return records

print(add_record("A"))
print(add_record("B"))


# Example 15: Data quality configuration

def validate_data(data, required_columns=None):
    if required_columns is None:
        required_columns = ["id", "name"]

    for column in required_columns:
        if column not in data:
            return "Missing: " + column

    return "Valid"

record = {"id": 1, "name": "Rahul"}

print(validate_data(record))
