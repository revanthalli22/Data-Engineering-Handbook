
# ============================================================
# PYTHON TYPE CONVERSION - COMPLETE REFERENCE EXAMPLES
# ============================================================

print("\n1. IMPLICIT CONVERSION")

a = 10
b = 5.5

result = a + b

print("Result:", result)
print("Type:", type(result))


print("\n2. INTEGER CONVERSION")

value = "100"
number = int(value)

print(number)
print(type(number))

price = 99.99
print("Float to integer:", int(price))

print("True to integer:", int(True))
print("False to integer:", int(False))


print("\n3. FLOAT CONVERSION")

value = "250.75"

number = float(value)

print(number)
print(type(number))

print("Integer to float:", float(100))
print("True to float:", float(True))


print("\n4. STRING CONVERSION")

age = 25

result = str(age)

print(result)
print(type(result))

message = "Age: " + str(age)

print(message)


print("\n5. BOOLEAN CONVERSION")

print(bool(0))
print(bool(1))
print(bool(0.0))
print(bool(""))
print(bool("Python"))
print(bool("False"))
print(bool([]))
print(bool([1, 2]))
print(bool(None))


print("\n6. LIST CONVERSION")

text = "Python"

print(list(text))

numbers = (10, 20, 30)

print(list(numbers))


print("\n7. TUPLE CONVERSION")

numbers = [10, 20, 30]

result = tuple(numbers)

print(result)
print(type(result))


print("\n8. SET CONVERSION")

numbers = [10, 20, 20, 30, 30]

result = set(numbers)

print(result)


print("\n9. FROZENSET CONVERSION")

numbers = [10, 20, 30]

result = frozenset(numbers)

print(result)


print("\n10. DICTIONARY CONVERSION")

data = [
    ("name", "Revanth"),
    ("age", 25)
]

result = dict(data)

print(result)


print("\n11. COMPLEX CONVERSION")

number = complex(2, 3)

print(number)
print(type(number))


print("\n12. INPUT CONVERSION")

# Uncomment to test interactively.

# age = input("Enter your age: ")
# age = int(age)
# print("Next year:", age + 1)


print("\n13. TYPEERROR EXAMPLE")

# Uncomment to see TypeError.

# age = 25
# result = age + " years"


print("\n14. VALUEERROR EXAMPLE")

# Uncomment to see ValueError.

# number = int("hello")


print("\n15. PRESERVING LEADING ZEROS")

customer_id = "00125"

print(customer_id)
print(type(customer_id))


print("\n16. CSV DATA CONVERSION")

customer_id = "101"
amount = "2500.50"

customer_id = int(customer_id)
amount = float(amount)

print("Customer ID:", customer_id)
print("Amount:", amount)


print("\n17. API RESPONSE CONVERSION")

api_response = {
    "customer_id": "101",
    "order_amount": "1500.75"
}

customer_id = int(api_response["customer_id"])
order_amount = float(api_response["order_amount"])

print(customer_id)
print(order_amount)


print("\n18. DATA CLEANING")

prices = ["100", "200", "300"]

numeric_prices = []

for price in prices:
    numeric_prices.append(float(price))

print(numeric_prices)


print("\n19. DUPLICATE REMOVAL")

customer_ids = [101, 102, 102, 103]

unique_customer_ids = set(customer_ids)

print(unique_customer_ids)


print("\n20. VALIDATED CONVERSION")

amount = "2500.50"

try:
    amount = float(amount)
    print("Valid amount:", amount)

except ValueError:
    print("Invalid amount")


print("\nTYPE CONVERSION EXAMPLES COMPLETED")
