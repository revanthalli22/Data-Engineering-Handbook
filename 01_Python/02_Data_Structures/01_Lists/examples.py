
# ============================================================
# PYTHON LISTS - COMPLETE PRACTICAL EXAMPLES
# ============================================================

print("\n1. CREATING LISTS")

empty_list = []
numbers = [10, 20, 30, 40]
names = ["Ravi", "Kumar", "Revanth"]
mixed_data = [101, "Revanth", 35000.50, True]

print(empty_list)
print(numbers)
print(names)
print(mixed_data)
print(type(numbers))


print("\n2. LIST CONSTRUCTOR")

numbers = list((10, 20, 30))
characters = list("Python")

print(numbers)
print(characters)


print("\n3. POSITIVE INDEXING")

customers = ["Ravi", "Kumar", "Revanth", "Arun"]

print(customers[0])
print(customers[1])
print(customers[2])
print(customers[3])


print("\n4. NEGATIVE INDEXING")

print(customers[-1])
print(customers[-2])


print("\n5. LIST SLICING")

numbers = [10, 20, 30, 40, 50, 60]

print(numbers[1:4])
print(numbers[2:])
print(numbers[:3])
print(numbers[:])
print(numbers[::2])
print(numbers[::-1])


print("\n6. UPDATING ELEMENTS")

customers = ["Ravi", "Kumar", "Revanth"]

customers[1] = "Arun"

print(customers)


print("\n7. APPEND METHOD")

numbers = [10, 20, 30]

numbers.append(40)

print(numbers)

numbers.append([50, 60])

print(numbers)


print("\n8. EXTEND METHOD")

numbers = [10, 20, 30]

numbers.extend([40, 50])

print(numbers)


print("\n9. INSERT METHOD")

numbers = [10, 20, 40]

numbers.insert(2, 30)

print(numbers)


print("\n10. REMOVE METHOD")

numbers = [10, 20, 30, 20]

numbers.remove(20)

print(numbers)


print("\n11. POP METHOD")

numbers = [10, 20, 30]

removed = numbers.pop()

print("Removed:", removed)
print("Remaining:", numbers)

removed = numbers.pop(0)

print("Removed:", removed)
print("Remaining:", numbers)


print("\n12. DEL KEYWORD")

numbers = [10, 20, 30, 40]

del numbers[1]

print(numbers)


print("\n13. CLEAR METHOD")

numbers = [10, 20, 30]

numbers.clear()

print(numbers)


print("\n14. MEMBERSHIP OPERATOR")

customers = ["Ravi", "Kumar", "Revanth"]

print("Revanth" in customers)
print("Arun" not in customers)


print("\n15. INDEX METHOD")

numbers = [10, 20, 30, 20]

print(numbers.index(20))


print("\n16. COUNT METHOD")

numbers = [10, 20, 20, 30, 20]

print(numbers.count(20))


print("\n17. SORT METHOD")

numbers = [40, 10, 30, 20]

numbers.sort()

print("Ascending:", numbers)

numbers.sort(reverse=True)

print("Descending:", numbers)


print("\n18. SORTED FUNCTION")

numbers = [40, 10, 30, 20]

result = sorted(numbers)

print("Original:", numbers)
print("Sorted:", result)


print("\n19. REVERSE METHOD")

numbers = [10, 20, 30]

numbers.reverse()

print(numbers)


print("\n20. COPY METHOD")

original = [10, 20, 30]

copied = original.copy()

copied.append(40)

print("Original:", original)
print("Copied:", copied)


print("\n21. DIRECT ASSIGNMENT")

a = [10, 20, 30]
b = a

b.append(40)

print("A:", a)
print("B:", b)


print("\n22. SHALLOW COPY")

original = [[10, 20], [30, 40]]

shallow = original.copy()

shallow[0].append(99)

print("Original:", original)
print("Shallow:", shallow)


print("\n23. DEEP COPY")

import copy

original = [[10, 20], [30, 40]]

deep = copy.deepcopy(original)

deep[0].append(99)

print("Original:", original)
print("Deep:", deep)


print("\n24. FOR LOOP")

customers = ["Ravi", "Kumar", "Revanth"]

for customer in customers:
    print(customer)


print("\n25. WHILE LOOP")

numbers = [10, 20, 30]

index = 0

while index < len(numbers):
    print(numbers[index])
    index += 1


print("\n26. ENUMERATE")

customers = ["Ravi", "Kumar", "Revanth"]

for index, customer in enumerate(customers):
    print(index, customer)


print("\n27. BUILT-IN FUNCTIONS")

numbers = [10, 20, 30, 40]

print("Length:", len(numbers))
print("Maximum:", max(numbers))
print("Minimum:", min(numbers))
print("Sum:", sum(numbers))
print("Any:", any(numbers))
print("All:", all(numbers))


print("\n28. LIST CONCATENATION")

a = [10, 20]
b = [30, 40]

result = a + b

print(result)


print("\n29. LIST REPETITION")

numbers = [1, 2]

print(numbers * 3)


print("\n30. NESTED LISTS")

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print(matrix[0])
print(matrix[1][2])


print("\n31. CUSTOMER DATA")

customer_ids = [101, 102, 103, 104]

for customer_id in customer_ids:
    print("Customer ID:", customer_id)


print("\n32. DATA ENGINEERING - SOURCE TABLES")

source_tables = [
    "OSBSTD",
    "OOLINE",
    "MITSTA",
    "FGLEDG"
]

for table in source_tables:
    print("Processing:", table)


print("\n33. DATA ENGINEERING - RECORD COUNTS")

record_counts = [1000, 2000, 3000, 4000]

total_records = sum(record_counts)

print("Total records:", total_records)


print("\n34. DATA ENGINEERING - DUPLICATE REMOVAL")

customer_ids = [101, 102, 102, 103, 103]

unique_ids = list(dict.fromkeys(customer_ids))

print("Original:", customer_ids)
print("Unique:", unique_ids)


print("\n35. DATA ENGINEERING - COLUMN VALIDATION")

required_columns = [
    "customer_id",
    "customer_name",
    "email"
]

actual_columns = [
    "customer_id",
    "customer_name",
    "email",
    "city"
]

missing_columns = []

for column in required_columns:
    if column not in actual_columns:
        missing_columns.append(column)

print("Missing columns:", missing_columns)


print("\n36. DATA ENGINEERING - FAILED RECORDS")

failed_records = [
    {"customer_id": 101, "reason": "Missing email"},
    {"customer_id": 102, "reason": "Invalid amount"}
]

for record in failed_records:
    print(record)


print("\nLIST EXAMPLES COMPLETED")
