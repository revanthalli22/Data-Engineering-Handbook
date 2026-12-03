# Python Nested Data Structures – Practice Questions and Solutions

Every question includes its answer, code and expected output.

---

# Section 1 – Beginner Level

## Q1. Create a nested list containing three students and their ages.

**Solution:**

```python
students = [
    ["Arun", 24],
    ["Ravi", 25],
    ["Priya", 23]
]

print(students)
```

**Output:**

```text
[['Arun', 24], ['Ravi', 25], ['Priya', 23]]
```

## Q2. Access the name of the second student.

**Solution:**

```python
students = [
    ["Arun", 24],
    ["Ravi", 25],
    ["Priya", 23]
]

print(students[1][0])
```

**Output:**

```text
Ravi
```

## Q3. Update the first student's age to 26.

**Solution:**

```python
students = [
    ["Arun", 24],
    ["Ravi", 25]
]

students[0][1] = 26

print(students)
```

**Output:**

```text
[['Arun', 26], ['Ravi', 25]]
```

## Q4. Create a nested dictionary containing two employees.

**Solution:**

```python
employees = {
    "emp101": {"name": "Arun", "department": "IT"},
    "emp102": {"name": "Ravi", "department": "HR"}
}

print(employees)
```

**Output:**

```text
{'emp101': {'name': 'Arun', 'department': 'IT'}, 'emp102': {'name': 'Ravi', 'department': 'HR'}}
```

## Q5. Access the department of employee `emp102`.

**Solution:**

```python
employees = {
    "emp101": {"name": "Arun", "department": "IT"},
    "emp102": {"name": "Ravi", "department": "HR"}
}

print(employees["emp102"]["department"])
```

**Output:**

```text
HR
```

## Q6. Add a new skill to an employee dictionary.

**Solution:**

```python
employee = {
    "name": "Arun",
    "skills": ["Python", "SQL"]
}

employee["skills"].append("PySpark")

print(employee)
```

**Output:**

```text
{'name': 'Arun', 'skills': ['Python', 'SQL', 'PySpark']}
```

## Q7. Create a list of dictionaries representing three employees.

**Solution:**

```python
employees = [
    {"emp_id": 101, "name": "Arun"},
    {"emp_id": 102, "name": "Ravi"},
    {"emp_id": 103, "name": "Priya"}
]

print(employees)
```

**Output:**

```text
[{'emp_id': 101, 'name': 'Arun'}, {'emp_id': 102, 'name': 'Ravi'}, {'emp_id': 103, 'name': 'Priya'}]
```

## Q8. Print the names of all employees in a list of dictionaries.

**Solution:**

```python
employees = [
    {"emp_id": 101, "name": "Arun"},
    {"emp_id": 102, "name": "Ravi"},
    {"emp_id": 103, "name": "Priya"}
]

for employee in employees:
    print(employee["name"])
```

**Output:**

```text
Arun
Ravi
Priya
```

---

# Section 2 – Intermediate Level

## Q9. Find employees who belong to the IT department.

**Solution:**

```python
employees = [
    {"name": "Arun", "department": "IT"},
    {"name": "Ravi", "department": "HR"},
    {"name": "Priya", "department": "IT"}
]

for employee in employees:
    if employee["department"] == "IT":
        print(employee["name"])
```

**Output:**

```text
Arun
Priya
```

## Q10. Calculate the total amount of all orders.

**Solution:**

```python
orders = [
    {"order_id": 1, "amount": 500},
    {"order_id": 2, "amount": 300},
    {"order_id": 3, "amount": 700}
]

total = 0

for order in orders:
    total += order["amount"]

print(total)
```

**Output:**

```text
1500
```

## Q11. Extract all customer names from nested order records.

**Solution:**

```python
orders = [
    {"order_id": 1, "customer": {"name": "Arun"}},
    {"order_id": 2, "customer": {"name": "Ravi"}},
    {"order_id": 3, "customer": {"name": "Priya"}}
]

for order in orders:
    print(order["customer"]["name"])
```

**Output:**

```text
Arun
Ravi
Priya
```

## Q12. Calculate the total quantity of products in an order.

**Solution:**

```python
order = {
    "order_id": 1001,
    "items": [
        {"product": "Laptop", "quantity": 1},
        {"product": "Mouse", "quantity": 2},
        {"product": "Keyboard", "quantity": 1}
    ]
}

total_quantity = 0

for item in order["items"]:
    total_quantity += item["quantity"]

print(total_quantity)
```

**Output:**

```text
4
```

## Q13. Safely access the city field when it may be missing.

**Solution:**

```python
customer = {
    "customer_id": 101,
    "details": {
        "name": "Arun"
    }
}

city = customer.get("details", {}).get("city", "Unknown")

print(city)
```

**Output:**

```text
Unknown
```

## Q14. Convert a nested customer record into a flat dictionary.

**Solution:**

```python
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

print(flat_record)
```

**Output:**

```text
{'customer_id': 101, 'name': 'Arun', 'city': 'Chennai'}
```

## Q15. Create a dictionary using employee IDs as keys and names as values.

**Solution:**

```python
employees = [
    {"emp_id": 101, "name": "Arun"},
    {"emp_id": 102, "name": "Ravi"},
    {"emp_id": 103, "name": "Priya"}
]

employee_lookup = {}

for employee in employees:
    employee_lookup[employee["emp_id"]] = employee["name"]

print(employee_lookup)
```

**Output:**

```text
{101: 'Arun', 102: 'Ravi', 103: 'Priya'}
```

---

# Section 3 – Challenging Level

## Q16. Find the employee with the highest salary.

**Solution:**

```python
employees = [
    {"name": "Arun", "salary": 40000},
    {"name": "Ravi", "salary": 35000},
    {"name": "Priya", "salary": 45000}
]

highest_employee = employees[0]

for employee in employees:
    if employee["salary"] > highest_employee["salary"]:
        highest_employee = employee

print(highest_employee)
```

**Output:**

```text
{'name': 'Priya', 'salary': 45000}
```

## Q17. Group employee names by department.

**Solution:**

```python
employees = [
    {"name": "Arun", "department": "IT"},
    {"name": "Ravi", "department": "HR"},
    {"name": "Kumar", "department": "IT"},
    {"name": "Priya", "department": "HR"}
]

grouped = {}

for employee in employees:
    department = employee["department"]

    if department not in grouped:
        grouped[department] = []

    grouped[department].append(employee["name"])

print(grouped)
```

**Output:**

```text
{'IT': ['Arun', 'Kumar'], 'HR': ['Ravi', 'Priya']}
```

## Q18. Calculate total order amount for each customer.

**Solution:**

```python
orders = [
    {"customer_id": 101, "amount": 500},
    {"customer_id": 102, "amount": 300},
    {"customer_id": 101, "amount": 700},
    {"customer_id": 102, "amount": 200}
]

totals = {}

for order in orders:
    customer_id = order["customer_id"]

    totals[customer_id] = (
        totals.get(customer_id, 0) + order["amount"]
    )

print(totals)
```

**Output:**

```text
{101: 1200, 102: 500}
```

## Q19. Find records with missing mandatory fields.

**Solution:**

```python
required_fields = ["customer_id", "name", "city"]

records = [
    {"customer_id": 101, "name": "Arun", "city": "Chennai"},
    {"customer_id": 102, "name": "Ravi"},
    {"customer_id": 103, "city": "Bangalore"}
]

for record in records:
    missing = []

    for field in required_fields:
        if field not in record:
            missing.append(field)

    if missing:
        print(record.get("customer_id"), missing)
```

**Output:**

```text
102 ['city', 'name']
103 ['name']
```

The missing field order follows `required_fields`.

## Q20. Extract all product names from multiple orders.

**Solution:**

```python
orders = [
    {
        "order_id": 1,
        "items": [
            {"product_name": "Laptop"},
            {"product_name": "Mouse"}
        ]
    },
    {
        "order_id": 2,
        "items": [
            {"product_name": "Keyboard"},
            {"product_name": "Monitor"}
        ]
    }
]

product_names = []

for order in orders:
    for item in order["items"]:
        product_names.append(item["product_name"])

print(product_names)
```

**Output:**

```text
['Laptop', 'Mouse', 'Keyboard', 'Monitor']
```

---

# Section 4 – Data Engineering Use Cases

## Q21. Transform nested API customer records into flat target rows.

**Solution:**

```python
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
    target_row = {
        "customer_id": record["customer"]["id"],
        "customer_name": record["customer"]["name"],
        "city": record["location"]["city"]
    }

    target_rows.append(target_row)

print(target_rows)
```

**Output:**

```text
[
    {'customer_id': 101, 'customer_name': 'Arun', 'city': 'Chennai'},
    {'customer_id': 102, 'customer_name': 'Ravi', 'city': 'Bangalore'}
]
```

**Explanation:** This resembles a transformation step in an API-to-database ETL pipeline.

## Q22. Group incoming sales records by product.

**Solution:**

```python
sales = [
    {"product": "Laptop", "amount": 50000},
    {"product": "Mouse", "amount": 1000},
    {"product": "Laptop", "amount": 45000},
    {"product": "Mouse", "amount": 1500}
]

product_totals = {}

for sale in sales:
    product = sale["product"]

    product_totals[product] = (
        product_totals.get(product, 0) + sale["amount"]
    )

print(product_totals)
```

**Output:**

```text
{'Laptop': 95000, 'Mouse': 2500}
```

## Q23. Compare expected and actual fields in a record.

**Solution:**

```python
expected_fields = {
    "customer_id",
    "customer_name",
    "city"
}

actual_record = {
    "customer_id": 101,
    "customer_name": "Arun",
    "country": "India"
}

actual_fields = set(actual_record.keys())

missing_fields = expected_fields - actual_fields
unexpected_fields = actual_fields - expected_fields

print("Missing:", missing_fields)
print("Unexpected:", unexpected_fields)
```

**Output:**

```text
Missing: {'city'}
Unexpected: {'country'}
```

## Q24. Transform a nested order into multiple product rows.

**Scenario:** One order has multiple products. Create one target row per product.

**Solution:**

```python
order = {
    "order_id": 1001,
    "customer_id": 101,
    "items": [
        {"product_id": 501, "quantity": 1},
        {"product_id": 502, "quantity": 2}
    ]
}

target_rows = []

for item in order["items"]:
    row = {
        "order_id": order["order_id"],
        "customer_id": order["customer_id"],
        "product_id": item["product_id"],
        "quantity": item["quantity"]
    }

    target_rows.append(row)

print(target_rows)
```

**Output:**

```text
[
    {'order_id': 1001, 'customer_id': 101, 'product_id': 501, 'quantity': 1},
    {'order_id': 1001, 'customer_id': 101, 'product_id': 502, 'quantity': 2}
]
```

**Explanation:** This is a simple parent-to-child record transformation. One nested order becomes multiple flat product rows.

## Q25. Calculate order totals and group them by customer.

**Solution:**

```python
orders = [
    {
        "customer_id": 101,
        "items": [
            {"amount": 500},
            {"amount": 300}
        ]
    },
    {
        "customer_id": 102,
        "items": [
            {"amount": 400}
        ]
    },
    {
        "customer_id": 101,
        "items": [
            {"amount": 200}
        ]
    }
]

customer_totals = {}

for order in orders:
    customer_id = order["customer_id"]

    order_total = 0

    for item in order["items"]:
        order_total += item["amount"]

    customer_totals[customer_id] = (
        customer_totals.get(customer_id, 0) + order_total
    )

print(customer_totals)
```

**Output:**

```text
{101: 1000, 102: 400}
```

---

# Section 5 – Output-Based Questions

## Q26. What is the output?

```python
data = [
    {"name": "Arun"},
    {"name": "Ravi"}
]

print(data[1]["name"])
```

**Answer:**

```text
Ravi
```

## Q27. What is the output?

```python
data = {
    "employee": {
        "name": "Arun",
        "skills": ["Python", "SQL"]
    }
}

print(data["employee"]["skills"][1])
```

**Answer:**

```text
SQL
```

## Q28. What is the output?

```python
data = [
    {"amount": 100},
    {"amount": 200},
    {"amount": 300}
]

total = 0

for record in data:
    total += record["amount"]

print(total)
```

**Answer:**

```text
600
```

## Q29. What is the output?

```python
data = {
    "name": "Arun",
    "skills": ["Python", "SQL"]
}

data["skills"].append("PySpark")

print(len(data["skills"]))
```

**Answer:**

```text
3
```

## Q30. What is the output?

```python
orders = [
    {"customer_id": 101, "amount": 500},
    {"customer_id": 101, "amount": 300}
]

total = 0

for order in orders:
    if order["customer_id"] == 101:
        total += order["amount"]

print(total)
```

**Answer:**

```text
800
```

---

# Final Revision Checklist

- [ ] I understand what nested data structures are.
- [ ] I can access and update nested lists.
- [ ] I can access and update nested dictionaries.
- [ ] I can process lists of dictionaries.
- [ ] I can work with dictionaries containing lists.
- [ ] I can access deeply nested JSON-like structures.
- [ ] I can iterate through nested records.
- [ ] I can safely access optional fields.
- [ ] I can flatten nested records.
- [ ] I can transform nested API records into flat rows.
- [ ] I can group and aggregate nested records.

**Module completion target:** Be comfortable reading nested JSON-like records, extracting fields and transforming them into flat records.
