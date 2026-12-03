# Python Nested Data Structures – Complete Beginner Notes

## 1. What Are Nested Data Structures?

A nested data structure means storing one data structure inside another data structure.

For example:
- A list inside a list.
- A dictionary inside a dictionary.
- A list inside a dictionary.
- A dictionary inside a list.
- A combination of lists and dictionaries.

### Simple example

```python
students = [
    ["Arun", 24],
    ["Ravi", 25],
    ["Priya", 23]
]

print(students)
```

Output:

```text
[['Arun', 24], ['Ravi', 25], ['Priya', 23]]
```

Here:
- The outer structure is a list.
- Each inner structure is also a list.
- Each inner list represents one student.

Nested structures help represent complex real-world information.

---

## 2. Why Do We Need Nested Data Structures?

Suppose an employee has:
- Employee ID
- Name
- Department
- Skills
- Address

A simple list can store these values, but it is difficult to understand which value represents which field.

A dictionary provides named fields, and its values can themselves be lists or dictionaries.

```python
employee = {
    "emp_id": 101,
    "name": "Arun",
    "department": "Data Engineering",
    "skills": ["Python", "SQL", "PySpark"],
    "address": {
        "city": "Chennai",
        "country": "India"
    }
}

print(employee)
```

Output:

```text
{'emp_id': 101, 'name': 'Arun', 'department': 'Data Engineering', 'skills': ['Python', 'SQL', 'PySpark'], 'address': {'city': 'Chennai', 'country': 'India'}}
```

This represents a more realistic employee record.

---

## 3. Nested Lists

A nested list is a list containing other lists.

### 3.1 Creating a nested list

```python
students = [
    ["Arun", 24],
    ["Ravi", 25],
    ["Priya", 23]
]

print(students)
```

Output:

```text
[['Arun', 24], ['Ravi', 25], ['Priya', 23]]
```

### 3.2 Accessing nested list elements

Use multiple indexes.

```python
students = [
    ["Arun", 24],
    ["Ravi", 25],
    ["Priya", 23]
]

print(students[0])
print(students[0][0])
print(students[1][1])
```

Output:

```text
['Arun', 24]
Arun
25
```

Explanation:

- `students[0]` gets the first inner list.
- `students[0][0]` gets the first element of the first inner list.
- `students[1][1]` gets the second element of the second inner list.

### 3.3 Updating nested list values

```python
students = [
    ["Arun", 24],
    ["Ravi", 25]
]

students[0][1] = 26

print(students)
```

Output:

```text
[['Arun', 26], ['Ravi', 25]]
```

### 3.4 Adding a new inner list

```python
students = [
    ["Arun", 24],
    ["Ravi", 25]
]

students.append(["Priya", 23])

print(students)
```

Output:

```text
[['Arun', 24], ['Ravi', 25], ['Priya', 23]]
```

### 3.5 Iterating through a nested list

```python
students = [
    ["Arun", 24],
    ["Ravi", 25],
    ["Priya", 23]
]

for student in students:
    print(student)
```

Output:

```text
['Arun', 24]
['Ravi', 25]
['Priya', 23]
```

Access individual values:

```python
for student in students:
    name = student[0]
    age = student[1]

    print("Name:", name, "Age:", age)
```

Output:

```text
Name: Arun Age: 24
Name: Ravi Age: 25
Name: Priya Age: 23
```

---

## 4. Nested Dictionaries

A nested dictionary is a dictionary containing another dictionary.

### 4.1 Creating a nested dictionary

```python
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

print(employees)
```

### 4.2 Accessing nested values

```python
print(employees["emp101"]["name"])
print(employees["emp102"]["department"])
```

Output:

```text
Arun
HR
```

### 4.3 Updating nested values

```python
employees["emp101"]["department"] = "Data Engineering"

print(employees["emp101"])
```

Output:

```text
{'name': 'Arun', 'department': 'Data Engineering'}
```

### 4.4 Adding a new nested key

```python
employees["emp101"]["city"] = "Chennai"

print(employees["emp101"])
```

Output:

```text
{'name': 'Arun', 'department': 'Data Engineering', 'city': 'Chennai'}
```

### 4.5 Adding a complete new employee

```python
employees["emp103"] = {
    "name": "Priya",
    "department": "Finance"
}

print(employees["emp103"])
```

Output:

```text
{'name': 'Priya', 'department': 'Finance'}
```

---

## 5. List of Dictionaries

This is one of the most important structures for Data Engineering.

A list of dictionaries stores multiple records. Each dictionary represents one record.

### Example

```python
employees = [
    {
        "emp_id": 101,
        "name": "Arun",
        "department": "IT"
    },
    {
        "emp_id": 102,
        "name": "Ravi",
        "department": "HR"
    },
    {
        "emp_id": 103,
        "name": "Priya",
        "department": "Finance"
    }
]

print(employees)
```

### 5.1 Accessing a record

```python
print(employees[0])
```

Output:

```text
{'emp_id': 101, 'name': 'Arun', 'department': 'IT'}
```

### 5.2 Accessing a field in a record

```python
print(employees[0]["name"])
print(employees[1]["department"])
```

Output:

```text
Arun
HR
```

Remember the access pattern:

```python
list_name[index]["dictionary_key"]
```

### 5.3 Iterating through a list of dictionaries

```python
for employee in employees:
    print(employee["name"])
```

Output:

```text
Arun
Ravi
Priya
```

### 5.4 Print complete employee details

```python
for employee in employees:
    print(
        employee["emp_id"],
        employee["name"],
        employee["department"]
    )
```

Output:

```text
101 Arun IT
102 Ravi HR
103 Priya Finance
```

### 5.5 Filter records using a condition

```python
for employee in employees:
    if employee["department"] == "IT":
        print(employee)
```

Output:

```text
{'emp_id': 101, 'name': 'Arun', 'department': 'IT'}
```

---

## 6. Dictionary Containing Lists

A dictionary can store lists as values.

```python
employee = {
    "name": "Arun",
    "skills": ["Python", "SQL", "PySpark"],
    "certifications": ["DP-700", "DP-600"]
}

print(employee["skills"])
print(employee["certifications"])
```

Output:

```text
['Python', 'SQL', 'PySpark']
['DP-700', 'DP-600']
```

### 6.1 Access an element inside the list

```python
print(employee["skills"][0])
```

Output:

```text
Python
```

### 6.2 Add a value to the nested list

```python
employee["skills"].append("Azure Data Factory")

print(employee["skills"])
```

Output:

```text
['Python', 'SQL', 'PySpark', 'Azure Data Factory']
```

### 6.3 Remove a value from the nested list

```python
employee["skills"].remove("SQL")

print(employee["skills"])
```

Output:

```text
['Python', 'PySpark', 'Azure Data Factory']
```

---

## 7. List Containing Dictionaries and Lists

Nested data can have multiple levels.

```python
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

print(orders[0]["customer"]["name"])
print(orders[1]["items"][0])
```

Output:

```text
Arun
Keyboard
```

Access pattern:

```python
orders[index]["customer"]["name"]
orders[index]["items"][list_index]
```

---

## 8. Iterating Through Complex Nested Structures

### 8.1 Iterate through a list of dictionaries

```python
orders = [
    {"order_id": 1001, "amount": 5000},
    {"order_id": 1002, "amount": 3000},
    {"order_id": 1003, "amount": 7000}
]

for order in orders:
    print(order["order_id"], order["amount"])
```

Output:

```text
1001 5000
1002 3000
1003 7000
```

### 8.2 Calculate the total order amount

```python
total = 0

for order in orders:
    total += order["amount"]

print(total)
```

Output:

```text
15000
```

### 8.3 Iterate through nested dictionaries

```python
employees = {
    "emp101": {"name": "Arun", "salary": 40000},
    "emp102": {"name": "Ravi", "salary": 35000}
}

for employee_id, details in employees.items():
    print(employee_id)
    print(details["name"])
    print(details["salary"])
```

Output:

```text
emp101
Arun
40000
emp102
Ravi
35000
```

---

## 9. Understanding JSON-Like Data

JSON is a common format for transferring data between systems.

Example JSON:

```json
{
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
```

Equivalent Python structure:

```python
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
```

### 9.1 Access nested JSON-like fields

```python
print(order["order_id"])
print(order["customer"]["name"])
print(order["items"][0]["product_name"])
```

Output:

```text
1001
Arun
Laptop
```

### 9.2 Iterate through the items

```python
for item in order["items"]:
    print(item["product_name"], item["quantity"])
```

Output:

```text
Laptop 1
Mouse 2
```

### 9.3 Calculate total quantity

```python
total_quantity = 0

for item in order["items"]:
    total_quantity += item["quantity"]

print(total_quantity)
```

Output:

```text
3
```

---

## 10. Safe Access to Nested Data

Sometimes an API response does not contain every expected field.

Direct access can raise `KeyError` or `IndexError`.

Example:

```python
customer = {
    "customer_id": 101,
    "details": {
        "name": "Arun"
    }
}

city = customer["details"]["city"]
```

This raises:

```text
KeyError: 'city'
```

### Use `get()` for optional dictionary keys

```python
city = customer.get("details", {}).get("city", "Unknown")

print(city)
```

Output:

```text
Unknown
```

Explanation:

- `customer.get("details", {})` returns the nested dictionary or an empty dictionary.
- The second `get("city", "Unknown")` safely retrieves the city.

### Safe access to a list element

```python
items = []

first_item = items[0] if items else None

print(first_item)
```

Output:

```text
None
```

This avoids an `IndexError` when the list is empty.

**Important:** `get()` helps with missing dictionary keys, but it does not automatically protect against every unexpected data type. Validate the structure when processing external data.

---

## 11. Flattening Nested Data

Flattening means converting nested records into a simpler structure with fields at one level.

### Example

Input:

```python
customer = {
    "customer_id": 101,
    "details": {
        "name": "Arun",
        "city": "Chennai"
    }
}
```

Flattened output:

```python
flat_customer = {
    "customer_id": customer["customer_id"],
    "customer_name": customer["details"]["name"],
    "city": customer["details"]["city"]
}

print(flat_customer)
```

Output:

```text
{'customer_id': 101, 'customer_name': 'Arun', 'city': 'Chennai'}
```

### Data Engineering relevance

APIs often return nested JSON, while target database tables may require flat columns.

A transformation step extracts the nested fields and prepares a flat record for loading.

---

## 12. Transform a List of Dictionaries

### Scenario

Input:

```python
employees = [
    {"emp_id": 101, "name": "Arun", "salary": 40000},
    {"emp_id": 102, "name": "Ravi", "salary": 35000},
    {"emp_id": 103, "name": "Priya", "salary": 45000}
]
```

### 12.1 Extract employee names

```python
names = []

for employee in employees:
    names.append(employee["name"])

print(names)
```

Output:

```text
['Arun', 'Ravi', 'Priya']
```

### 12.2 Filter employees with salary above 40000

```python
high_salary_employees = []

for employee in employees:
    if employee["salary"] > 40000:
        high_salary_employees.append(employee)

print(high_salary_employees)
```

Output:

```text
[{'emp_id': 103, 'name': 'Priya', 'salary': 45000}]
```

### 12.3 Create a dictionary using employee IDs as keys

```python
employee_lookup = {}

for employee in employees:
    employee_lookup[employee["emp_id"]] = employee["name"]

print(employee_lookup)
```

Output:

```text
{101: 'Arun', 102: 'Ravi', 103: 'Priya'}
```

---

## 13. Common Errors in Nested Structures

### Mistake 1: Incorrect index

```python
students = [["Arun", 24], ["Ravi", 25]]

print(students[2])
```

Raises `IndexError` because only indexes `0` and `1` exist.

### Mistake 2: Incorrect dictionary key

```python
employee = {"name": "Arun"}

print(employee["salary"])
```

Raises `KeyError`.

### Mistake 3: Confusing list and dictionary access

```python
employees = [
    {"name": "Arun"},
    {"name": "Ravi"}
]

print(employees[0]["name"])
```

Correct access requires:
- List index `[0]`.
- Dictionary key `["name"]`.

### Mistake 4: Assuming every record has the same fields

Different API records may have different optional fields.

Use `get()` and validation where appropriate.

### Mistake 5: Modifying a nested structure without understanding references

Nested lists and dictionaries are mutable objects. Shallow copies may share nested objects. Use `copy.deepcopy()` when a fully independent nested copy is required.

---

## 14. Data Engineering Use Cases

### Use case 1: Process API order records

```python
orders = [
    {
        "order_id": 1001,
        "customer": {"name": "Arun"},
        "amount": 5000
    },
    {
        "order_id": 1002,
        "customer": {"name": "Ravi"},
        "amount": 3000
    }
]

for order in orders:
    print(
        order["order_id"],
        order["customer"]["name"],
        order["amount"]
    )
```

Output:

```text
1001 Arun 5000
1002 Ravi 3000
```

### Use case 2: Transform API records into database rows

```python
api_records = [
    {
        "customer": {
            "id": 101,
            "name": "Arun"
        },
        "location": {
            "city": "Chennai"
        }
    },
    {
        "customer": {
            "id": 102,
            "name": "Ravi"
        },
        "location": {
            "city": "Bangalore"
        }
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

print(target_rows)
```

Output:

```text
[
    {'customer_id': 101, 'customer_name': 'Arun', 'city': 'Chennai'},
    {'customer_id': 102, 'customer_name': 'Ravi', 'city': 'Bangalore'}
]
```

### Use case 3: Validate required fields

```python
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
```

Output:

```text
Missing fields: ['city']
```

### Use case 4: Group orders by customer

```python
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

print(customer_orders)
```

Output:

```text
{
    101: [
        {'customer_id': 101, 'order_id': 1, 'amount': 500},
        {'customer_id': 101, 'order_id': 3, 'amount': 700}
    ],
    102: [
        {'customer_id': 102, 'order_id': 2, 'amount': 300}
    ]
}
```

---

## 15. Interview Questions and Answers

### Q1. What is a nested data structure?

**Answer:** A data structure that contains another data structure as an element or value.

### Q2. What is a list of dictionaries?

**Answer:** A list where each element is a dictionary, commonly used to represent multiple records.

### Q3. How do you access a dictionary inside a list?

**Answer:** Use the list index followed by the dictionary key, such as `employees[0]["name"]`.

### Q4. How do you access a nested dictionary value?

**Answer:** Use chained keys, such as `employee["address"]["city"]`.

### Q5. What is JSON?

**Answer:** JSON is a text-based data interchange format commonly used by APIs. JSON objects map to Python dictionaries when parsed.

### Q6. What is flattening?

**Answer:** Flattening converts nested records into a simpler structure with fields at one level.

### Q7. Why are nested structures important in Data Engineering?

**Answer:** APIs, event messages and semi-structured data commonly contain nested JSON. Data engineers extract, validate and transform these structures into target schemas.

### Q8. What is the difference between a list of dictionaries and a dictionary of lists?

**Answer:**

- List of dictionaries: Each dictionary represents a record.
- Dictionary of lists: Each key represents a field or category, and its list stores associated values.

### Q9. How do you safely access a potentially missing nested field?

**Answer:** Use chained `get()` calls with default dictionaries and default values, after validating expected data types where necessary.

### Q10. What can happen when you shallow-copy a nested dictionary?

**Answer:** The outer dictionary is copied, but nested mutable objects may still be shared.

---

## 16. Quick Revision

| Structure | Example |
|---|---|
| List inside a list | `[[1, 2], [3, 4]]` |
| Dictionary inside a dictionary | `{"emp": {"name": "Arun"}}` |
| List of dictionaries | `[{"id": 1}, {"id": 2}]` |
| Dictionary containing a list | `{"skills": ["Python", "SQL"]}` |
| Dictionary containing a list of dictionaries | `{"items": [{"id": 1}, {"id": 2}]}` |
| Access nested list | `data[0][1]` |
| Access nested dictionary | `data["emp"]["name"]` |
| Access dictionary in list | `data[0]["name"]` |
| Safe dictionary access | `data.get("name", "Unknown")` |
| Deep copy | `copy.deepcopy(data)` |

**Final takeaway:** Nested structures are essential for processing JSON, API responses, event data and complex records. Practise accessing, iterating, validating, flattening and transforming them.
