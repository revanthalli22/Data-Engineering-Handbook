# Python Dictionaries – Executable Examples
# Module: 02_Data_Structures / 04_Dictionaries

print("\n===== 1. CREATING DICTIONARIES =====")

# Example 1: Create a dictionary
employee = {
    "emp_id": 101,
    "name": "Arun",
    "department": "IT"
}
print("Employee:", employee)

# Example 2: Create an empty dictionary
empty_dict = {}
print("Empty dictionary:", empty_dict)
print("Type:", type(empty_dict))

# Example 3: Create using dict()
student = dict(name="Ravi", age=24, course="Python")
print("Student:", student)

# Example 4: Create from key-value pairs
pairs = [("name", "Kumar"), ("age", 25)]
person = dict(pairs)
print("Person:", person)

# Example 5: Duplicate keys
data = {"name": "Arun", "name": "Ravi"}
print("Duplicate key result:", data)


print("\n===== 2. ACCESSING VALUES =====")

# Example 6: Access using square brackets
employee = {"name": "Arun", "age": 25}
print("Name:", employee["name"])

# Example 7: Access using get()
print("Age:", employee.get("age"))

# Example 8: Get a missing key with a default
print("Salary:", employee.get("salary", 0))


print("\n===== 3. ADDING AND UPDATING =====")

# Example 9: Add a new key
employee["department"] = "Data Engineering"
print("After adding:", employee)

# Example 10: Update an existing key
employee["age"] = 26
print("After updating:", employee)

# Example 11: Update multiple values
employee.update({
    "salary": 40000,
    "city": "Chennai"
})
print("After update():", employee)


print("\n===== 4. REMOVING ITEMS =====")

# Example 12: Remove using pop()
employee = {
    "name": "Arun",
    "age": 25,
    "department": "IT"
}

removed_value = employee.pop("age")
print("Removed value:", removed_value)
print("Remaining dictionary:", employee)

# Example 13: Pop a missing key with a default
result = employee.pop("salary", 0)
print("Missing key default:", result)

# Example 14: Remove last inserted item
employee["city"] = "Chennai"
removed_pair = employee.popitem()
print("Removed pair:", removed_pair)
print("Remaining:", employee)

# Example 15: Delete a specific key
del employee["department"]
print("After del:", employee)

# Example 16: Clear all items
employee.clear()
print("After clear:", employee)


print("\n===== 5. KEYS, VALUES AND ITEMS =====")

employee = {
    "name": "Arun",
    "age": 25,
    "department": "IT"
}

# Example 17: Get all keys
print("Keys:", employee.keys())

# Example 18: Get all values
print("Values:", employee.values())

# Example 19: Get all key-value pairs
print("Items:", employee.items())


print("\n===== 6. ITERATING THROUGH DICTIONARIES =====")

# Example 20: Iterate through keys
for key in employee:
    print("Key:", key)

# Example 21: Iterate through values
for value in employee.values():
    print("Value:", value)

# Example 22: Iterate through keys and values
for key, value in employee.items():
    print(key, ":", value)


print("\n===== 7. MEMBERSHIP AND LENGTH =====")

# Example 23: Check whether a key exists
print("name exists:", "name" in employee)
print("salary exists:", "salary" in employee)

# Example 24: Check whether a value exists
print("Arun is a value:", "Arun" in employee.values())

# Example 25: Count key-value pairs
print("Dictionary length:", len(employee))


print("\n===== 8. NESTED DICTIONARIES =====")

# Example 26: Create a nested dictionary
employees = {
    "emp101": {
        "name": "Arun",
        "department": "IT"
    },
    "emp102": {
        "name": "Ravi",
        "department": "HR"
    }
}

print("Nested dictionary:", employees)

# Example 27: Access nested values
print("Employee 101 name:", employees["emp101"]["name"])
print("Employee 102 department:",
      employees["emp102"]["department"])

# Example 28: Update a nested value
employees["emp101"]["department"] = "Data Engineering"
print("Updated employee:", employees["emp101"])

# Example 29: Add a nested field
employees["emp101"]["city"] = "Chennai"
print("Employee with city:", employees["emp101"])


print("\n===== 9. DICTIONARIES CONTAINING LISTS =====")

# Example 30: Store a list as a dictionary value
employee = {
    "name": "Arun",
    "skills": ["Python", "SQL", "PySpark"]
}

print("Skills:", employee["skills"])
print("First skill:", employee["skills"][0])

# Example 31: Add a value to the nested list
employee["skills"].append("Azure Data Factory")
print("Updated skills:", employee["skills"])


print("\n===== 10. JSON PROCESSING =====")

import json

# Example 32: Python dictionary to JSON string
customer = {
    "customer_id": 101,
    "customer_name": "Arun",
    "city": "Chennai"
}

json_data = json.dumps(customer)

print("JSON string:", json_data)
print("JSON data type:", type(json_data))

# Example 33: JSON string to Python dictionary
json_string = '{"customer_id": 102, "customer_name": "Ravi"}'

customer_data = json.loads(json_string)

print("Python dictionary:", customer_data)
print("Python data type:", type(customer_data))
print("Customer name:", customer_data["customer_name"])


print("\n===== 11. DICTIONARY COMPREHENSION =====")

# Example 34: Create a dictionary of squares
numbers = [1, 2, 3, 4, 5]

squares = {
    number: number ** 2
    for number in numbers
}

print("Squares:", squares)

# Example 35: Dictionary comprehension with condition
even_squares = {
    number: number ** 2
    for number in numbers
    if number % 2 == 0
}

print("Even squares:", even_squares)


print("\n===== 12. COPYING DICTIONARIES =====")

# Example 36: Assignment creates another reference
original = {"name": "Arun", "age": 25}
copied = original

copied["age"] = 30

print("Original after assignment:", original)
print("Copied after assignment:", copied)

# Example 37: Shallow copy
original = {"name": "Arun", "age": 25}
copied = original.copy()

copied["age"] = 30

print("Original:", original)
print("Shallow copy:", copied)

# Example 38: Deep copy
import copy

original = {
    "name": "Arun",
    "skills": ["Python", "SQL"]
}

copied = copy.deepcopy(original)
copied["skills"].append("PySpark")

print("Original skills:", original["skills"])
print("Deep copied skills:", copied["skills"])


print("\n===== 13. USEFUL DICTIONARY METHODS =====")

# Example 39: setdefault()
employee = {"name": "Arun"}

result = employee.setdefault("department", "IT")

print("setdefault result:", result)
print("Employee:", employee)

# Example 40: fromkeys()
columns = ["id", "name", "city"]

column_data = dict.fromkeys(columns, None)

print("fromkeys result:", column_data)

# Example 41: Separate lists using comprehension
column_data = {column: [] for column in columns}

column_data["id"].append(101)

print("Separate list values:", column_data)


print("\n===== 14. DATA ENGINEERING USE CASES =====")

# Example 42: API response processing
api_response = """
{
    "customer_id": 101,
    "customer_name": "Arun",
    "city": "Chennai",
    "status": "active"
}
"""

customer = json.loads(api_response)

print("API customer ID:", customer["customer_id"])
print("API customer name:", customer["customer_name"])


# Example 43: Pipeline configuration
pipeline_config = {
    "pipeline_name": "CUSTOMER_LOAD",
    "source": "POSTGRES",
    "target": "AZURE_SQL",
    "load_type": "INCREMENTAL",
    "is_active": True
}

print("Pipeline:", pipeline_config["pipeline_name"])
print("Load type:", pipeline_config["load_type"])


# Example 44: Column mapping
column_mapping = {
    "CUST_ID": "customer_id",
    "CUST_NAME": "customer_name",
    "CITY": "customer_city"
}

source_column = "CUST_NAME"

target_column = column_mapping.get(source_column)

print("Mapped column:", target_column)


# Example 45: Count record occurrences
customer_ids = [101, 102, 101, 103, 102, 101]

counts = {}

for customer_id in customer_ids:
    counts[customer_id] = counts.get(customer_id, 0) + 1

print("Customer counts:", counts)


# Example 46: Group employees by department
employees = [
    {"name": "Arun", "department": "IT"},
    {"name": "Ravi", "department": "HR"},
    {"name": "Kumar", "department": "IT"}
]

grouped = {}

for employee in employees:
    department = employee["department"]

    if department not in grouped:
        grouped[department] = []

    grouped[department].append(employee["name"])

print("Grouped employees:", grouped)


# Example 47: Handle optional API fields
api_record = {
    "customer_id": 101,
    "customer_name": "Arun"
}

email = api_record.get("email", "Not Provided")

print("Email:", email)


# Example 48: Flatten a nested dictionary
customer = {
    "customer_id": 101,
    "details": {
        "name": "Arun",
        "city": "Chennai"
    }
}

flat_record = {
    "customer_id": customer["customer_id"],
    "name": customer["details"]["name"],
    "city": customer["details"]["city"]
}

print("Flattened record:", flat_record)


print("\n===== END OF PYTHON DICTIONARY EXAMPLES =====")
