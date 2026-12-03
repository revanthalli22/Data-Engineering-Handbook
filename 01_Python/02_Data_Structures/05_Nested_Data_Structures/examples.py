# Python Nested Data Structures – Executable Examples
# Module: 02_Data_Structures / 05_Nested_Data_Structures

print("\n===== 1. NESTED LISTS =====")

# Example 1: Create a nested list
students = [
    ["Arun", 24],
    ["Ravi", 25],
    ["Priya", 23]
]
print("Students:", students)

# Example 2: Access nested elements
print("First student:", students[0])
print("First student's name:", students[0][0])
print("Second student's age:", students[1][1])

# Example 3: Update nested list value
students[0][1] = 26
print("After update:", students)

# Example 4: Add a new inner list
students.append(["Kumar", 22])
print("After append:", students)

# Example 5: Iterate through nested lists
for student in students:
    print("Name:", student[0], "Age:", student[1])


print("\n===== 2. NESTED DICTIONARIES =====")

# Example 6: Create a nested dictionary
employees = {
    "emp101": {"name": "Arun", "department": "IT"},
    "emp102": {"name": "Ravi", "department": "HR"}
}
print("Employees:", employees)

# Example 7: Access nested values
print("Employee 101:", employees["emp101"]["name"])
print("Employee 102 department:",
      employees["emp102"]["department"])

# Example 8: Update nested value
employees["emp101"]["department"] = "Data Engineering"
print("Updated employee:", employees["emp101"])

# Example 9: Add nested field
employees["emp101"]["city"] = "Chennai"
print("Employee with city:", employees["emp101"])

# Example 10: Add a new employee
employees["emp103"] = {
    "name": "Priya",
    "department": "Finance"
}
print("New employee:", employees["emp103"])


print("\n===== 3. LIST OF DICTIONARIES =====")

# Example 11: Create a list of dictionaries
employees = [
    {"emp_id": 101, "name": "Arun", "department": "IT"},
    {"emp_id": 102, "name": "Ravi", "department": "HR"},
    {"emp_id": 103, "name": "Priya", "department": "Finance"}
]
print("Employee records:", employees)

# Example 12: Access one record
print("First record:", employees[0])

# Example 13: Access a field
print("First employee name:", employees[0]["name"])

# Example 14: Iterate through records
for employee in employees:
    print(employee["name"])

# Example 15: Filter by department
for employee in employees:
    if employee["department"] == "IT":
        print("IT employee:", employee)


print("\n===== 4. DICTIONARY CONTAINING LISTS =====")

# Example 16: Create dictionary with list values
employee = {
    "name": "Arun",
    "skills": ["Python", "SQL", "PySpark"]
}
print("Employee:", employee)

# Example 17: Access a list element
print("First skill:", employee["skills"][0])

# Example 18: Add a skill
employee["skills"].append("Azure Data Factory")
print("Updated skills:", employee["skills"])

# Example 19: Remove a skill
employee["skills"].remove("SQL")
print("After removal:", employee["skills"])


print("\n===== 5. COMPLEX NESTED STRUCTURES =====")

# Example 20: Dictionary containing nested dictionary and list
orders = [
    {
        "order_id": 1001,
        "customer": {
            "customer_id": 101,
            "name": "Arun"
        },
        "items": ["Laptop", "Mouse"]
    },
    {
        "order_id": 1002,
        "customer": {
            "customer_id": 102,
            "name": "Ravi"
        },
        "items": ["Keyboard", "Monitor"]
    }
]

# Example 21: Access deeply nested values
print("First customer:", orders[0]["customer"]["name"])
print("Second order item:", orders[1]["items"][0])

# Example 22: Iterate through nested orders
for order in orders:
    print("Order:", order["order_id"])
    print("Customer:", order["customer"]["name"])

    for item in order["items"]:
        print("Item:", item)


print("\n===== 6. PROCESSING NESTED ORDER ITEMS =====")

# Example 23: Create detailed order records
order = {
    "order_id": 1001,
    "customer": {
        "customer_id": 101,
        "name": "Arun"
    },
    "items": [
        {
            "product_id": 501,
            "product_name": "Laptop",
            "quantity": 1
        },
        {
            "product_id": 502,
            "product_name": "Mouse",
            "quantity": 2
        }
    ]
}

print("Order ID:", order["order_id"])
print("Customer:", order["customer"]["name"])

# Example 24: Iterate through products
for item in order["items"]:
    print(item["product_name"], item["quantity"])

# Example 25: Calculate total quantity
total_quantity = 0

for item in order["items"]:
    total_quantity += item["quantity"]

print("Total quantity:", total_quantity)


print("\n===== 7. SAFE ACCESS =====")

# Example 26: Safely access missing nested dictionary key
customer = {
    "customer_id": 101,
    "details": {"name": "Arun"}
}

city = customer.get("details", {}).get("city", "Unknown")
print("City:", city)

# Example 27: Safely access an empty list
items = []
first_item = items[0] if items else None
print("First item:", first_item)


print("\n===== 8. FLATTENING NESTED DATA =====")

# Example 28: Flatten one nested customer record
customer = {
    "customer_id": 101,
    "details": {
        "name": "Arun",
        "city": "Chennai"
    }
}

flat_customer = {
    "customer_id": customer["customer_id"],
    "customer_name": customer["details"]["name"],
    "city": customer["details"]["city"]
}

print("Flattened customer:", flat_customer)


print("\n===== 9. TRANSFORM LIST OF DICTIONARIES =====")

employees = [
    {"emp_id": 101, "name": "Arun", "salary": 40000},
    {"emp_id": 102, "name": "Ravi", "salary": 35000},
    {"emp_id": 103, "name": "Priya", "salary": 45000}
]

# Example 29: Extract names
names = []

for employee in employees:
    names.append(employee["name"])

print("Names:", names)

# Example 30: Filter employees by salary
high_salary_employees = []

for employee in employees:
    if employee["salary"] > 40000:
        high_salary_employees.append(employee)

print("High salary employees:", high_salary_employees)

# Example 31: Build employee lookup dictionary
employee_lookup = {}

for employee in employees:
    employee_lookup[employee["emp_id"]] = employee["name"]

print("Employee lookup:", employee_lookup)


print("\n===== 10. DATA ENGINEERING USE CASES =====")

# Example 32: Transform nested API records into flat rows
api_records = [
    {
        "customer": {"id": 101, "name": "Arun"},
        "location": {"city": "Chennai"}
    },
    {
        "customer": {"id": 102, "name": "Ravi"},
        "location": {"city": "Bangalore"}
    }
]

target_rows = []

for record in api_records:
    row = {
        "customer_id": record["customer"]["id"],
        "customer_name": record["customer"]["name"],
        "city": record["location"]["city"]
    }

    target_rows.append(row)

print("Target rows:", target_rows)

# Example 33: Validate mandatory fields
required_fields = ["customer_id", "customer_name", "city"]

record = {
    "customer_id": 101,
    "customer_name": "Arun"
}

missing_fields = []

for field in required_fields:
    if field not in record:
        missing_fields.append(field)

print("Missing fields:", missing_fields)

# Example 34: Group orders by customer
orders = [
    {"customer_id": 101, "order_id": 1, "amount": 500},
    {"customer_id": 102, "order_id": 2, "amount": 300},
    {"customer_id": 101, "order_id": 3, "amount": 700}
]

customer_orders = {}

for order in orders:
    customer_id = order["customer_id"]

    if customer_id not in customer_orders:
        customer_orders[customer_id] = []

    customer_orders[customer_id].append(order)

print("Grouped orders:", customer_orders)

# Example 35: Calculate order totals by customer
customer_totals = {}

for order in orders:
    customer_id = order["customer_id"]

    customer_totals[customer_id] = (
        customer_totals.get(customer_id, 0) + order["amount"]
    )

print("Customer totals:", customer_totals)


print("\n===== END OF NESTED DATA STRUCTURE EXAMPLES =====")
