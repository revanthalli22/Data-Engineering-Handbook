
# ============================================================
# PYTHON TUPLES - COMPLETE PRACTICAL EXAMPLES
# ============================================================

print("\n1. CREATING TUPLES")

empty_tuple = ()
numbers = (10, 20, 30, 40)
names = ("Ravi", "Kumar", "Revanth")
mixed_data = (101, "Revanth", 35000.50, True)

print(empty_tuple)
print(numbers)
print(names)
print(mixed_data)
print(type(numbers))


print("\n2. TUPLE CONSTRUCTOR")

numbers = tuple([10, 20, 30])
characters = tuple("Python")

print(numbers)
print(characters)


print("\n3. SINGLE ELEMENT TUPLE")

value = (10,)

print(value)
print(type(value))

not_a_tuple = (10)

print(not_a_tuple)
print(type(not_a_tuple))


print("\n4. TUPLE PACKING")

employee = "Revanth", 25, "Data Engineering"

print(employee)
print(type(employee))


print("\n5. TUPLE UNPACKING")

employee = ("Revanth", 25, "Data Engineering")

name, age, department = employee

print(name)
print(age)
print(department)


print("\n6. EXTENDED UNPACKING")

numbers = (10, 20, 30, 40, 50)

first, *middle, last = numbers

print(first)
print(middle)
print(last)


print("\n7. POSITIVE INDEXING")

employees = ("Ravi", "Kumar", "Revanth", "Arun")

print(employees[0])
print(employees[1])
print(employees[2])


print("\n8. NEGATIVE INDEXING")

print(employees[-1])
print(employees[-2])


print("\n9. TUPLE SLICING")

numbers = (10, 20, 30, 40, 50, 60)

print(numbers[1:4])
print(numbers[2:])
print(numbers[:3])
print(numbers[::2])
print(numbers[::-1])


print("\n10. TUPLE IMMUTABILITY")

numbers = (10, 20, 30)

print(numbers)

# Uncomment to see TypeError:
# numbers[0] = 100


print("\n11. MUTABLE OBJECT INSIDE TUPLE")

data = (10, [20, 30], 40)

data[1].append(50)

print(data)


print("\n12. COUNT METHOD")

numbers = (10, 20, 20, 30, 20)

print(numbers.count(20))


print("\n13. INDEX METHOD")

numbers = (10, 20, 30, 20)

print(numbers.index(20))


print("\n14. BUILT-IN FUNCTIONS")

numbers = (10, 20, 30, 40)

print("Length:", len(numbers))
print("Maximum:", max(numbers))
print("Minimum:", min(numbers))
print("Sum:", sum(numbers))
print("Any:", any(numbers))
print("All:", all(numbers))


print("\n15. SORTED FUNCTION")

numbers = (40, 10, 30, 20)

result = sorted(numbers)

print(result)
print(type(result))

sorted_tuple = tuple(sorted(numbers))

print(sorted_tuple)
print(type(sorted_tuple))


print("\n16. TUPLE CONCATENATION")

a = (10, 20)
b = (30, 40)

result = a + b

print(result)


print("\n17. TUPLE REPETITION")

numbers = (10, 20)

print(numbers * 3)


print("\n18. MEMBERSHIP OPERATORS")

employees = ("Ravi", "Kumar", "Revanth")

print("Revanth" in employees)
print("Arun" not in employees)


print("\n19. FOR LOOP")

employees = ("Ravi", "Kumar", "Revanth")

for employee in employees:
    print(employee)


print("\n20. WHILE LOOP")

numbers = (10, 20, 30)

index = 0

while index < len(numbers):
    print(numbers[index])
    index += 1


print("\n21. ENUMERATE")

employees = ("Ravi", "Kumar", "Revanth")

for index, employee in enumerate(employees):
    print(index, employee)


print("\n22. NESTED TUPLES")

employees = (
    ("Revanth", 25),
    ("Ravi", 28),
    ("Kumar", 30)
)

print(employees[0])
print(employees[1][0])


print("\n23. TUPLE TO LIST")

numbers = (10, 20, 30)

temporary_list = list(numbers)

temporary_list.append(40)

numbers = tuple(temporary_list)

print(numbers)


print("\n24. LIST TO TUPLE")

numbers = [10, 20, 30]

result = tuple(numbers)

print(result)


print("\n25. TUPLE AS DICTIONARY KEY")

location = {
    (13.0827, 80.2707): "Chennai",
    (12.9716, 77.5946): "Bengaluru"
}

print(location[(13.0827, 80.2707)])


print("\n26. DATABASE CONFIGURATION")

database_config = (
    "localhost",
    5432,
    "customer_db",
    "postgres"
)

host, port, database, username = database_config

print("Host:", host)
print("Port:", port)
print("Database:", database)
print("Username:", username)


print("\n27. DATA ENGINEERING - TABLE METADATA")

source_table = (
    "PostgreSQL",
    "OSBSTD",
    "customer_orders",
    "Incremental"
)

source, table, description, load_type = source_table

print("Source:", source)
print("Table:", table)
print("Load Type:", load_type)


print("\n28. DATA ENGINEERING - PIPELINE RESULT")

pipeline_result = (
    "SALES_ETL",
    50000,
    48000,
    "Completed"
)

pipeline_name, extracted, loaded, status = pipeline_result

failed = extracted - loaded

print("Pipeline:", pipeline_name)
print("Extracted:", extracted)
print("Loaded:", loaded)
print("Failed:", failed)
print("Status:", status)


print("\n29. DATABASE QUERY RESULT")

query_result = [
    (101, "Revanth", 2500),
    (102, "Ravi", 3500),
    (103, "Kumar", 4500)
]

for row in query_result:
    customer_id, name, amount = row

    print(customer_id, name, amount)


print("\n30. MULTIPLE RETURN VALUES")

def calculate_records(extracted, loaded):

    failed = extracted - loaded

    return extracted, loaded, failed


result = calculate_records(50000, 48000)

print(result)


print("\n31. COORDINATES")

coordinates = (13.0827, 80.2707)

latitude, longitude = coordinates

print("Latitude:", latitude)
print("Longitude:", longitude)


print("\nTUPLE EXAMPLES COMPLETED")
