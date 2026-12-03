
# ============================================================
# PYTHON OPERATORS - COMPLETE REFERENCE EXAMPLES
# ============================================================

print("\n1. ARITHMETIC OPERATORS")

a = 10
b = 3

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor Division:", a // b)
print("Modulus:", a % b)
print("Exponentiation:", a ** b)


print("\n2. COMPARISON OPERATORS")

print("Equal:", a == b)
print("Not Equal:", a != b)
print("Greater:", a > b)
print("Less:", a < b)
print("Greater or Equal:", a >= b)
print("Less or Equal:", a <= b)


print("\n3. CHAINED COMPARISONS")

age = 25

print("Eligible:", 18 <= age <= 60)


print("\n4. ASSIGNMENT OPERATORS")

records = 1000

records += 500
print("Addition:", records)

records -= 200
print("Subtraction:", records)

records *= 2
print("Multiplication:", records)

records /= 2
print("Division:", records)

records //= 2
print("Floor Division:", records)

records %= 100
print("Modulus:", records)

records **= 2
print("Exponentiation:", records)


print("\n5. LOGICAL OPERATORS")

age = 25
experience = 2

print("AND:", age >= 18 and experience >= 2)
print("OR:", age >= 18 or experience >= 5)
print("NOT:", not age < 18)


print("\n6. BITWISE OPERATORS")

x = 5
y = 3

print("AND:", x & y)
print("OR:", x | y)
print("XOR:", x ^ y)
print("NOT:", ~x)
print("Left Shift:", x << 1)
print("Right Shift:", x >> 1)


print("\n7. MEMBERSHIP OPERATORS")

tables = ["customers", "orders", "products"]

print("customers in tables:", "customers" in tables)
print("employees in tables:", "employees" in tables)
print("employees not in tables:", "employees" not in tables)


print("\n8. MEMBERSHIP IN STRINGS")

text = "Data Engineering"

print("Data in text:", "Data" in text)
print("Python in text:", "Python" in text)


print("\n9. MEMBERSHIP IN DICTIONARIES")

employee = {
    "name": "Revanth",
    "age": 25
}

print("name in keys:", "name" in employee)
print("Revanth in dictionary:", "Revanth" in employee)
print("Revanth in values:", "Revanth" in employee.values())


print("\n10. IDENTITY OPERATORS")

value1 = None
value2 = None

print("Same object:", value1 is value2)
print("Different object:", value1 is not value2)


print("\n11. EQUALITY VS IDENTITY")

list1 = [1, 2, 3]
list2 = [1, 2, 3]

print("Equal values:", list1 == list2)
print("Same object:", list1 is list2)


print("\n12. OPERATOR PRECEDENCE")

result1 = 10 + 5 * 2
result2 = (10 + 5) * 2

print("Without parentheses:", result1)
print("With parentheses:", result2)


print("\n13. SHORT-CIRCUIT EVALUATION")

age = 20

result = age >= 18 or 10 / 0 > 1

print(result)

print(0 or 100)
print(10 and 20)


print("\n14. ETL RECORD VALIDATION")

expected_records = 10000
loaded_records = 10000

if loaded_records == expected_records:
    print("Record validation successful")


print("\n15. FAILED RECORD CALCULATION")

extracted_records = 50000
loaded_records = 48000

failed_records = extracted_records - loaded_records

print("Extracted:", extracted_records)
print("Loaded:", loaded_records)
print("Failed:", failed_records)


print("\n16. PIPELINE STATUS VALIDATION")

pipeline_status = "Completed"

if pipeline_status == "Completed" or pipeline_status == "Success":
    print("Pipeline execution finished")
else:
    print("Pipeline requires attention")


print("\n17. SCHEMA VALIDATION")

required_columns = ["customer_id", "name", "email"]

actual_columns = [
    "customer_id",
    "name",
    "email",
    "city"
]

missing_columns = []

for column in required_columns:
    if column not in actual_columns:
        missing_columns.append(column)

print("Missing columns:", missing_columns)


print("\nOPERATORS EXAMPLES COMPLETED")
