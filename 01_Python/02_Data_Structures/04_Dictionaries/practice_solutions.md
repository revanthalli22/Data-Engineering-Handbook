# Python Dictionaries – Practice Questions and Solutions

Every question includes the answer, code and expected output for future revision.

---

# Section 1 – Beginner Level

## Q1. Create an employee dictionary with ID, name and department.

**Solution:**

```python
employee = {
    "emp_id": 101,
    "name": "Arun",
    "department": "IT"
}

print(employee)
```

**Output:**

```text
{'emp_id': 101, 'name': 'Arun', 'department': 'IT'}
```

## Q2. Access the employee name using its key.

**Solution:**

```python
employee = {
    "emp_id": 101,
    "name": "Arun",
    "department": "IT"
}

print(employee["name"])
```

**Output:**

```text
Arun
```

## Q3. Create an empty dictionary and print its type.

**Solution:**

```python
data = {}

print(data)
print(type(data))
```

**Output:**

```text
{}
<class 'dict'>
```

## Q4. Add a new key called `salary` with value `40000`.

**Solution:**

```python
employee = {
    "name": "Arun",
    "department": "IT"
}

employee["salary"] = 40000

print(employee)
```

**Output:**

```text
{'name': 'Arun', 'department': 'IT', 'salary': 40000}
```

## Q5. Update an employee's department.

**Solution:**

```python
employee = {
    "name": "Arun",
    "department": "IT"
}

employee["department"] = "Data Engineering"

print(employee)
```

**Output:**

```text
{'name': 'Arun', 'department': 'Data Engineering'}
```

## Q6. Retrieve a missing key using `get()` with a default value.

**Solution:**

```python
employee = {
    "name": "Arun",
    "age": 25
}

salary = employee.get("salary", 0)

print(salary)
```

**Output:**

```text
0
```

## Q7. Remove the age key using `pop()`.

**Solution:**

```python
employee = {
    "name": "Arun",
    "age": 25,
    "department": "IT"
}

removed_value = employee.pop("age")

print("Removed:", removed_value)
print(employee)
```

**Output:**

```text
Removed: 25
{'name': 'Arun', 'department': 'IT'}
```

## Q8. Print all dictionary keys.

**Solution:**

```python
employee = {
    "name": "Arun",
    "age": 25,
    "department": "IT"
}

for key in employee.keys():
    print(key)
```

**Output:**

```text
name
age
department
```

## Q9. Print all dictionary values.

**Solution:**

```python
employee = {
    "name": "Arun",
    "age": 25,
    "department": "IT"
}

for value in employee.values():
    print(value)
```

**Output:**

```text
Arun
25
IT
```

## Q10. Print all keys and values using `items()`.

**Solution:**

```python
employee = {
    "name": "Arun",
    "age": 25,
    "department": "IT"
}

for key, value in employee.items():
    print(key, ":", value)
```

**Output:**

```text
name : Arun
age : 25
department : IT
```

---

# Section 2 – Intermediate Level

## Q11. Count the number of key-value pairs.

**Solution:**

```python
employee = {
    "name": "Arun",
    "age": 25,
    "department": "IT",
    "city": "Chennai"
}

print(len(employee))
```

**Output:**

```text
4
```

## Q12. Check whether the key `salary` exists.

**Solution:**

```python
employee = {
    "name": "Arun",
    "age": 25
}

if "salary" in employee:
    print("Salary exists")
else:
    print("Salary does not exist")
```

**Output:**

```text
Salary does not exist
```

## Q13. Merge two dictionaries using `update()`.

**Solution:**

```python
employee = {
    "name": "Arun",
    "age": 25
}

additional_data = {
    "department": "IT",
    "city": "Chennai"
}

employee.update(additional_data)

print(employee)
```

**Output:**

```text
{'name': 'Arun', 'age': 25, 'department': 'IT', 'city': 'Chennai'}
```

## Q14. Create a dictionary from two lists.

**Solution:**

```python
keys = ["name", "age", "city"]
values = ["Arun", 25, "Chennai"]

employee = dict(zip(keys, values))

print(employee)
```

**Output:**

```text
{'name': 'Arun', 'age': 25, 'city': 'Chennai'}
```

Explanation: `zip()` pairs elements from the two lists. If their lengths differ, it stops at the shorter iterable.

## Q15. Access a nested dictionary value.

**Solution:**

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

print(employees["emp101"]["name"])
```

**Output:**

```text
Arun
```

## Q16. Add a new skill to a list stored inside a dictionary.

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

## Q17. Create a dictionary containing squares of numbers from 1 to 5.

**Solution:**

```python
squares = {}

for number in range(1, 6):
    squares[number] = number ** 2

print(squares)
```

**Output:**

```text
{1: 1, 2: 4, 3: 9, 4: 16, 5: 25}
```

## Q18. Create the same dictionary using dictionary comprehension.

**Solution:**

```python
squares = {
    number: number ** 2
    for number in range(1, 6)
}

print(squares)
```

**Output:**

```text
{1: 1, 2: 4, 3: 9, 4: 16, 5: 25}
```

## Q19. Find the key associated with the highest value.

**Solution:**

```python
sales = {
    "Chennai": 50000,
    "Bangalore": 75000,
    "Hyderabad": 60000
}

highest_city = max(sales, key=sales.get)

print(highest_city)
print(sales[highest_city])
```

**Output:**

```text
Bangalore
75000
```

Explanation: `max()` iterates through dictionary keys and uses `sales.get` to compare their values.

## Q20. Count how many times each character occurs in a string.

**Solution:**

```python
text = "python"

counts = {}

for character in text:
    counts[character] = counts.get(character, 0) + 1

print(counts)
```

**Output:**

```text
{'p': 1, 'y': 1, 't': 1, 'h': 1, 'o': 1, 'n': 1}
```

---

# Section 3 – Challenging Level

## Q21. Count duplicate values in a list using a dictionary.

**Solution:**

```python
numbers = [10, 20, 10, 30, 20, 10, 40]

counts = {}

for number in numbers:
    counts[number] = counts.get(number, 0) + 1

duplicates = {}

for number, count in counts.items():
    if count > 1:
        duplicates[number] = count

print(duplicates)
```

**Output:**

```text
{10: 3, 20: 2}
```

Explanation:
- First dictionary counts every value.
- Second dictionary keeps only values occurring more than once.

## Q22. Group names by department.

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

## Q23. Flatten a simple nested dictionary.

**Solution:**

```python
customer = {
    "customer_id": 101,
    "details": {
        "name": "Arun",
        "city": "Chennai"
    }
}

flat_customer = {
    "customer_id": customer["customer_id"],
    "name": customer["details"]["name"],
    "city": customer["details"]["city"]
}

print(flat_customer)
```

**Output:**

```text
{'customer_id': 101, 'name': 'Arun', 'city': 'Chennai'}
```

## Q24. Find common keys between two dictionaries.

**Solution:**

```python
source = {
    "customer_id": 101,
    "name": "Arun",
    "city": "Chennai"
}

target = {
    "customer_id": 101,
    "name": "Arun",
    "country": "India"
}

common_keys = source.keys() & target.keys()

print(common_keys)
```

**Output (set order may vary):**

```text
{'customer_id', 'name'}
```

## Q25. Find keys missing in the target dictionary.

**Solution:**

```python
source = {
    "customer_id": 101,
    "name": "Arun",
    "city": "Chennai"
}

target = {
    "customer_id": 101,
    "name": "Arun"
}

missing_keys = source.keys() - target.keys()

print(missing_keys)
```

**Output:**

```text
{'city'}
```

---

# Section 4 – Data Engineering Use Cases

## Q26. Process a JSON API response and extract customer details.

**Scenario:** An API returns customer data as a JSON string. Convert it into a Python dictionary and extract the required fields.

**Solution:**

```python
import json

api_response = """
{
    "customer_id": 101,
    "customer_name": "Arun",
    "city": "Chennai",
    "status": "active"
}
"""

customer = json.loads(api_response)

customer_id = customer["customer_id"]
customer_name = customer["customer_name"]
city = customer["city"]

print("Customer ID:", customer_id)
print("Customer Name:", customer_name)
print("City:", city)
```

**Output:**

```text
Customer ID: 101
Customer Name: Arun
City: Chennai
```

**Data Engineering explanation:** This is a common pattern when consuming REST API responses before transforming and loading the data.

## Q27. Handle missing fields in an API response.

**Scenario:** The API sometimes does not return an email address.

**Solution:**

```python
api_record = {
    "customer_id": 101,
    "customer_name": "Arun"
}

email = api_record.get("email", "Not Provided")

print("Email:", email)
```

**Output:**

```text
Email: Not Provided
```

**Data Engineering explanation:** Optional fields should be handled carefully so that missing API fields do not unnecessarily stop the pipeline.

## Q28. Create a column mapping dictionary and transform a source record.

**Scenario:** Source column names are different from target column names.

**Solution:**

```python
column_mapping = {
    "CUST_ID": "customer_id",
    "CUST_NAME": "customer_name",
    "CITY": "customer_city"
}

source_record = {
    "CUST_ID": 101,
    "CUST_NAME": "Arun",
    "CITY": "Chennai"
}

target_record = {}

for source_column, value in source_record.items():
    target_column = column_mapping.get(source_column)

    if target_column is not None:
        target_record[target_column] = value

print(target_record)
```

**Output:**

```text
{'customer_id': 101, 'customer_name': 'Arun', 'customer_city': 'Chennai'}
```

**Data Engineering explanation:** This demonstrates metadata-driven column mapping. A real ETL pipeline may use mapping metadata to standardize source fields before loading a target table.

## Q29. Count the number of records for each status.

**Scenario:** A source dataset contains customer records with different statuses. Count the records for each status.

**Solution:**

```python
records = [
    {"customer_id": 101, "status": "active"},
    {"customer_id": 102, "status": "inactive"},
    {"customer_id": 103, "status": "active"},
    {"customer_id": 104, "status": "active"},
    {"customer_id": 105, "status": "inactive"}
]

status_counts = {}

for record in records:
    status = record["status"]

    status_counts[status] = status_counts.get(status, 0) + 1

print(status_counts)
```

**Output:**

```text
{'active': 3, 'inactive': 2}
```

**Data Engineering explanation:** This is a simple aggregation pattern. Similar counts are often produced during data-quality validation and pipeline monitoring.

## Q30. Validate mandatory fields in a source record.

**Scenario:** A customer record must contain `customer_id`, `customer_name` and `city`. Check whether all required keys are present.

**Solution:**

```python
required_fields = {
    "customer_id",
    "customer_name",
    "city"
}

source_record = {
    "customer_id": 101,
    "customer_name": "Arun"
}

missing_fields = required_fields - source_record.keys()

if missing_fields:
    print("Validation Failed")
    print("Missing fields:", missing_fields)
else:
    print("Validation Passed")
```

**Output (the missing field is shown as a set):**

```text
Validation Failed
Missing fields: {'city'}
```

**Data Engineering explanation:** This is a basic schema validation check. In production, you would also validate null values, data types and business rules.

---

# Section 5 – Output-Based Interview Questions

## Q31. What is the output?

```python
data = {
    "name": "Arun",
    "age": 25,
    "name": "Ravi"
}

print(data)
```

**Answer:**

```text
{'name': 'Ravi', 'age': 25}
```

Explanation: The latest value for the duplicate key is retained.

## Q32. What is the output?

```python
data = {
    "a": 10,
    "b": 20
}

print(data.get("c"))
print(data.get("c", 100))
```

**Answer:**

```text
None
100
```

Explanation: `get()` returns `None` by default or the supplied default value.

## Q33. What is the output?

```python
data = {
    "name": "Arun",
    "age": 25
}

print("Arun" in data)
print("Arun" in data.values())
```

**Answer:**

```text
False
True
```

Explanation: Membership on a dictionary checks keys by default.

## Q34. What is the output?

```python
data = {
    "a": 10,
    "b": 20
}

result = data.update({"c": 30})

print(result)
print(data)
```

**Answer:**

```text
None
{'a': 10, 'b': 20, 'c': 30}
```

Explanation: `update()` modifies the original dictionary and returns `None`.

## Q35. What is the output?

```python
data = {
    "a": 10,
    "b": 20,
    "c": 30
}

removed = data.popitem()

print(removed)
print(data)
```

**Answer:**

```text
('c', 30)
{'a': 10, 'b': 20}
```

Explanation: `popitem()` removes the last inserted key-value pair.

---

# Final Revision Checklist

- [ ] I understand key-value pairs.
- [ ] I can create empty and non-empty dictionaries.
- [ ] I understand dictionary keys must be unique.
- [ ] I can access values using square brackets and `get()`.
- [ ] I can add and update dictionary entries.
- [ ] I understand `pop()`, `popitem()`, `del` and `clear()`.
- [ ] I can use `keys()`, `values()` and `items()`.
- [ ] I can iterate through dictionaries.
- [ ] I can work with nested dictionaries.
- [ ] I can store lists inside dictionaries.
- [ ] I understand JSON and `json.loads()` / `json.dumps()`.
- [ ] I understand dictionary comprehension.
- [ ] I understand assignment, shallow copy and deep copy.
- [ ] I can count values and group records using dictionaries.
- [ ] I can process API responses and create column mappings.
- [ ] I can perform basic mandatory-field validation.

**Module completion target:** You should be comfortable reading JSON, extracting nested values, updating records and writing simple dictionary-based transformations without copying examples.
