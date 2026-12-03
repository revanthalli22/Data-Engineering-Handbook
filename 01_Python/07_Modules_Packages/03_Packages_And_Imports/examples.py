# Packages and Imports – Python Examples

# The following examples demonstrate package concepts.
# For real import examples, create the folder structure
# shown in the comments and save each module separately.


# 01. Package structure example
#
# project/
#     main.py
#     utilities/
#         __init__.py
#         calculations.py


# 02. Define a function as if it were in calculations.py
def add(a, b):
    return a + b


print("02. Addition:", add(10, 20))


# 03. Define a validation function
def validate_id(value):
    return value is not None


print("\n03. Valid ID:", validate_id(101))


# 04. Define a transformation function
def uppercase_name(name):
    return name.strip().upper()


print("\n04. Uppercase:", uppercase_name(" ravi "))


# 05. Multiple utility functions
def count_records(records):
    return len(records)


def calculate_total(values):
    return sum(values)


records = [{"id": 1}, {"id": 2}, {"id": 3}]

print("\n05. Record count:", count_records(records))
print("Total:", calculate_total([100, 200, 300]))


# 06. Absolute import syntax demonstration
#
# In main.py:
# from utilities.calculations import add
#
# print(add(10, 20))


# 07. Import a module from a package
#
# import utilities.calculations
#
# print(utilities.calculations.add(10, 20))


# 08. Import with alias
#
# import utilities.calculations as calc
#
# print(calc.add(10, 20))


# 09. Relative import syntax
#
# Inside utilities/report.py:
# from .calculations import add


# 10. Expose a function through __init__.py
#
# utilities/__init__.py:
# from .calculations import add
#
# main.py:
# from utilities import add
# print(add(5, 5))


# 11. Simulate package-based data validation
def validate_customer(record):
    required_fields = ["customer_id", "name"]

    return all(
        field in record and record[field] is not None
        for field in required_fields
    )


customer = {"customer_id": 101, "name": "Ravi"}

print("\n11. Customer valid:", validate_customer(customer))


# 12. Simulate transformation module
def transform_customer(record):
    return {
        "customer_id": record["customer_id"],
        "customer_name": record["name"].strip().upper()
    }


print(
    "\n12. Transformed customer:",
    transform_customer(customer)
)


# 13. Simulate separate ingestion function
def read_source_data():
    return [
        {"id": 1, "amount": 100},
        {"id": 2, "amount": 200}
    ]


source_data = read_source_data()

print("\n13. Source data:", source_data)


# 14. Simulate separate transformation function
def transform_orders(rows):
    return [
        {
            "order_id": row["id"],
            "amount": row["amount"],
            "amount_with_tax": row["amount"] * 1.18
        }
        for row in rows
    ]


transformed_data = transform_orders(source_data)

print("\n14. Transformed orders:", transformed_data)


# 15. Simulate validation package
def validate_orders(rows):
    return all(
        row["amount"] >= 0
        for row in rows
    )


print("\n15. Orders valid:", validate_orders(transformed_data))


# 16. Use explicit imports from standard library
from collections import Counter

statuses = ["SUCCESS", "FAILED", "SUCCESS"]

print("\n16. Status counts:", dict(Counter(statuses)))


# 17. Avoid wildcard import
#
# Preferred:
# from math import sqrt
#
# result = sqrt(64)
#
# Avoid:
# from math import *


# 18. Demonstrate subpackage structure
#
# project/
#     main.py
#     etl/
#         __init__.py
#         ingestion/
#             __init__.py
#             reader.py
#         validation/
#             __init__.py
#             checks.py
#
# Example absolute import:
# from etl.ingestion.reader import read_source_data
# from etl.validation.checks import validate_customer


# 19. Create a package-style pipeline coordinator
def run_pipeline():
    rows = read_source_data()
    transformed = transform_orders(rows)
    valid = validate_orders(transformed)

    if valid:
        print("Pipeline validation successful")
    else:
        print("Pipeline validation failed")


print("\n19. Pipeline coordinator:")
run_pipeline()


# 20. Main guard
def main():
    print("\n20. Application started")


if __name__ == "__main__":
    main()
