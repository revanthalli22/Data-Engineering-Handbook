# Python Comprehensions – Executable Examples
# Module: 02_Data_Structures / 06_Comprehensions

print("\n===== 1. NORMAL LOOP VS LIST COMPREHENSION =====")

# Example 1: Create squares using a normal loop
numbers = [1, 2, 3, 4, 5]

squares = []

for number in numbers:
    squares.append(number ** 2)

print("Normal loop:", squares)

# Example 2: Create squares using list comprehension
squares = [number ** 2 for number in numbers]

print("List comprehension:", squares)


print("\n===== 2. BASIC LIST COMPREHENSION =====")

# Example 3: Copy elements into a new list
result = [number for number in numbers]
print("Copied numbers:", result)

# Example 4: Square numbers
squares = [number ** 2 for number in numbers]
print("Squares:", squares)

# Example 5: Convert names to uppercase
names = ["arun", "ravi", "priya"]

uppercase_names = [name.upper() for name in names]
print("Uppercase:", uppercase_names)

# Example 6: Extract employee names
employees = [
    {"name": "Arun", "salary": 40000},
    {"name": "Ravi", "salary": 35000},
    {"name": "Priya", "salary": 45000}
]

employee_names = [employee["name"] for employee in employees]
print("Employee names:", employee_names)


print("\n===== 3. LIST COMPREHENSION WITH CONDITIONS =====")

# Example 7: Even numbers
numbers = [1, 2, 3, 4, 5, 6]

even_numbers = [
    number for number in numbers
    if number % 2 == 0
]

print("Even numbers:", even_numbers)

# Example 8: Odd numbers
odd_numbers = [
    number for number in numbers
    if number % 2 != 0
]

print("Odd numbers:", odd_numbers)

# Example 9: Numbers greater than 3
greater_numbers = [
    number for number in numbers
    if number > 3
]

print("Greater than 3:", greater_numbers)

# Example 10: Names starting with A
names = ["Arun", "Ravi", "Anil", "Priya"]

a_names = [
    name for name in names
    if name.startswith("A")
]

print("Names starting with A:", a_names)

# Example 11: Filter employees by salary
high_salary = [
    employee for employee in employees
    if employee["salary"] > 40000
]

print("High salary employees:", high_salary)


print("\n===== 4. LIST COMPREHENSION WITH IF-ELSE =====")

# Example 12: Label numbers as even or odd
numbers = [1, 2, 3, 4, 5]

labels = [
    "Even" if number % 2 == 0 else "Odd"
    for number in numbers
]

print("Labels:", labels)

# Example 13: Pass or fail
marks = [35, 75, 45, 90, 25]

results = [
    "Pass" if mark >= 40 else "Fail"
    for mark in marks
]

print("Results:", results)


print("\n===== 5. NESTED LIST COMPREHENSION =====")

# Example 14: Flatten a nested list
matrix = [
    [1, 2],
    [3, 4],
    [5, 6]
]

flattened = [
    number
    for row in matrix
    for number in row
]

print("Flattened:", flattened)

# Example 15: Extract all values greater than 3
greater_values = [
    number
    for row in matrix
    for number in row
    if number > 3
]

print("Greater values:", greater_values)


print("\n===== 6. SET COMPREHENSION =====")

# Example 16: Create a set of squares
numbers = [1, 2, 2, 3, 3, 4]

squares = {
    number ** 2
    for number in numbers
}

print("Unique squares:", squares)

# Example 17: Set of even numbers
numbers = [1, 2, 3, 4, 5, 6]

even_set = {
    number
    for number in numbers
    if number % 2 == 0
}

print("Even set:", even_set)

# Example 18: Unique uppercase letters
word = "python"

letters = {
    character.upper()
    for character in word
}

print("Unique uppercase letters:", letters)


print("\n===== 7. DICTIONARY COMPREHENSION =====")

# Example 19: Create a squares dictionary
numbers = [1, 2, 3, 4, 5]

squares = {
    number: number ** 2
    for number in numbers
}

print("Squares dictionary:", squares)

# Example 20: Even squares
even_squares = {
    number: number ** 2
    for number in numbers
    if number % 2 == 0
}

print("Even squares:", even_squares)

# Example 21: Convert names to uppercase
names = ["arun", "ravi", "priya"]

uppercase_dict = {
    name: name.upper()
    for name in names
}

print("Uppercase dictionary:", uppercase_dict)

# Example 22: Create dictionary from two lists
keys = ["name", "age", "city"]
values = ["Arun", 25, "Chennai"]

person = {
    key: value
    for key, value in zip(keys, values)
}

print("Person:", person)


print("\n===== 8. COMPREHENSION WITH EXISTING DICTIONARIES =====")

# Example 23: Increase employee salaries by 10%
salaries = {
    "Arun": 40000,
    "Ravi": 35000,
    "Priya": 45000
}

updated_salaries = {
    name: salary * 1.10
    for name, salary in salaries.items()
}

print("Updated salaries:", updated_salaries)

# Example 24: Filter high salaries
high_salaries = {
    name: salary
    for name, salary in salaries.items()
    if salary > 40000
}

print("High salaries:", high_salaries)


print("\n===== 9. GENERATOR EXPRESSIONS =====")

# Example 25: Create a generator
numbers = [1, 2, 3, 4, 5]

squares_generator = (
    number ** 2
    for number in numbers
)

print("Generator object:", squares_generator)
print("Generator values:", list(squares_generator))

# Example 26: Sum squares without creating a list
total = sum(number ** 2 for number in numbers)

print("Sum of squares:", total)


print("\n===== 10. STRING COMPREHENSIONS =====")

# Example 27: Convert characters to uppercase
word = "python"

uppercase_letters = [
    character.upper()
    for character in word
]

print("Uppercase letters:", uppercase_letters)

# Example 28: Extract vowels
word = "dataengineering"

vowels = [
    character
    for character in word
    if character in "aeiou"
]

print("Vowels:", vowels)


print("\n===== 11. NESTED DATA COMPREHENSIONS =====")

# Example 29: Extract employee names
employees = [
    {"name": "Arun", "salary": 40000},
    {"name": "Ravi", "salary": 35000},
    {"name": "Priya", "salary": 45000}
]

names = [
    employee["name"]
    for employee in employees
]

print("Employee names:", names)

# Example 30: Filter employees
high_salary_employees = [
    employee
    for employee in employees
    if employee["salary"] > 40000
]

print("High salary employees:", high_salary_employees)

# Example 31: Extract nested product names
orders = [
    {
        "order_id": 1,
        "items": [
            {"product": "Laptop"},
            {"product": "Mouse"}
        ]
    },
    {
        "order_id": 2,
        "items": [
            {"product": "Keyboard"}
        ]
    }
]

product_names = [
    item["product"]
    for order in orders
    for item in order["items"]
]

print("Product names:", product_names)


print("\n===== 12. DATA ENGINEERING USE CASES =====")

# Example 32: Extract customer IDs
customers = [
    {"customer_id": 101, "name": "Arun"},
    {"customer_id": 102, "name": "Ravi"},
    {"customer_id": 103, "name": "Priya"}
]

customer_ids = [
    customer["customer_id"]
    for customer in customers
]

print("Customer IDs:", customer_ids)

# Example 33: Filter active customers
customers = [
    {"customer_id": 101, "status": "active"},
    {"customer_id": 102, "status": "inactive"},
    {"customer_id": 103, "status": "active"}
]

active_customers = [
    customer
    for customer in customers
    if customer["status"] == "active"
]

print("Active customers:", active_customers)

# Example 34: Build a customer lookup dictionary
customers = [
    {"customer_id": 101, "name": "Arun"},
    {"customer_id": 102, "name": "Ravi"}
]

customer_lookup = {
    customer["customer_id"]: customer["name"]
    for customer in customers
}

print("Customer lookup:", customer_lookup)

# Example 35: Extract unique source columns
source_records = [
    {"customer_id": 101, "name": "Arun"},
    {"customer_id": 102, "name": "Ravi"}
]

all_columns = {
    column
    for record in source_records
    for column in record.keys()
}

print("Unique columns:", all_columns)

# Example 36: Convert source records into target format
source_records = [
    {"CUST_ID": 101, "CUST_NAME": "Arun"},
    {"CUST_ID": 102, "CUST_NAME": "Ravi"}
]

target_records = [
    {
        "customer_id": record["CUST_ID"],
        "customer_name": record["CUST_NAME"]
    }
    for record in source_records
]

print("Target records:", target_records)

# Example 37: Calculate total order amount using generator expression
orders = [
    {"order_id": 1, "amount": 500},
    {"order_id": 2, "amount": 300},
    {"order_id": 3, "amount": 700}
]

total_amount = sum(order["amount"] for order in orders)

print("Total order amount:", total_amount)


print("\n===== END OF COMPREHENSION EXAMPLES =====")
