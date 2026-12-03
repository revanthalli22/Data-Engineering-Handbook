
# ============================================================
# PYTHON VARIABLES AND DATA TYPES - COMPLETE EXAMPLES
# ============================================================

print("\n1. BASIC VARIABLES")

name = "Revanth"
age = 25
salary = 35000.50
is_active = True

print(name, age, salary, is_active)


print("\n2. VARIABLE REASSIGNMENT")

records = 1000
print("Initial:", records)

records = 2500
print("Updated:", records)


print("\n3. DYNAMIC TYPING")

value = 100
print(value, type(value))

value = "Python"
print(value, type(value))

value = 25.5
print(value, type(value))


print("\n4. VARIABLE NAMING")

employee_name = "Revanth"
total_records = 5000
source_database = "PostgreSQL"

print(employee_name)
print(total_records)
print(source_database)


print("\n5. MULTIPLE ASSIGNMENT")

name, age, city = "Revanth", 25, "Chennai"

print(name, age, city)


print("\n6. SAME VALUE ASSIGNMENT")

a = b = c = 100

print(a, b, c)


print("\n7. VARIABLE UNPACKING")

employee = ("Revanth", 25, "Data Engineering")

name, age, department = employee

print(name)
print(age)
print(department)


print("\n8. AUGMENTED ASSIGNMENT")

number = 10

number += 5
print(number)

number -= 3
print(number)

number *= 2
print(number)


print("\n9. CONSTANTS")

PI = 3.14159
MAX_RETRIES = 3

print(PI, MAX_RETRIES)


print("\n10. NUMERIC DATA TYPES")

integer_value = 100
float_value = 25.5
complex_value = 2 + 3j

print(integer_value, type(integer_value))
print(float_value, type(float_value))
print(complex_value, type(complex_value))


print("\n11. BOOLEAN DATA TYPE")

is_active = True
is_deleted = False

print(is_active, type(is_active))
print(is_deleted, type(is_deleted))


print("\n12. STRING DATA TYPE")

name = "Revanth"
company = 'GainInsights'
description = """Python is useful
for Data Engineering."""

print(name)
print(company)
print(description)


print("\n13. LIST DATA TYPE")

customers = ["Ravi", "Kumar", "Revanth"]

customers.append("Arun")

print(customers)


print("\n14. TUPLE DATA TYPE")

employee = ("Revanth", 25, "Data Engineering")

print(employee)
print(type(employee))


print("\n15. RANGE DATA TYPE")

numbers = range(1, 6)

print(list(numbers))


print("\n16. SET DATA TYPE")

numbers = {10, 20, 20, 30}

print(numbers)


print("\n17. FROZENSET DATA TYPE")

numbers = frozenset([10, 20, 30])

print(numbers)


print("\n18. DICTIONARY DATA TYPE")

employee = {
    "name": "Revanth",
    "age": 25,
    "department": "Data Engineering"
}

print(employee)
print(employee["name"])


print("\n19. NONE DATA TYPE")

result = None

print(result)
print(type(result))


print("\n20. MUTABLE OBJECT")

numbers = [10, 20, 30]

numbers.append(40)

print(numbers)


print("\n21. IMMUTABLE OBJECT")

name = "Python"

name = name + " Programming"

print(name)


print("\n22. TYPE FUNCTION")

name = "Revanth"
age = 25
salary = 35000.50
is_active = True

print(type(name))
print(type(age))
print(type(salary))
print(type(is_active))


print("\n23. ISINSTANCE FUNCTION")

age = 25

print(isinstance(age, int))
print(isinstance(age, str))


print("\n24. OBJECT IDENTITY")

a = [1, 2, 3]
b = a

print(id(a))
print(id(b))

b.append(4)

print(a)
print(b)


print("\n25. DATA ENGINEERING EXAMPLE")

pipeline_metadata = {
    "pipeline_name": "SALES_ETL",
    "source_table": "OSBSTD",
    "target_table": "CUS_ORD_IVC_FCT",
    "extracted_records": 50000,
    "loaded_records": 48000,
    "status": "Completed"
}

print("Pipeline:", pipeline_metadata["pipeline_name"])
print("Source:", pipeline_metadata["source_table"])
print("Target:", pipeline_metadata["target_table"])
print("Extracted:", pipeline_metadata["extracted_records"])
print("Loaded:", pipeline_metadata["loaded_records"])
print("Status:", pipeline_metadata["status"])

print("\nVARIABLES AND DATA TYPES COMPLETED")
