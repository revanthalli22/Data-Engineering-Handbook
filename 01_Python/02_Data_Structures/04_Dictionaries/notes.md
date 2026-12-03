# Python Dictionaries – Complete Beginner Notes

## 1. What is a Dictionary?

A **dictionary** is a built-in Python data structure that stores information in **key-value pairs**.

Each item has:
- **Key:** Identifies the value.
- **Value:** The information associated with that key.

### Example

```python
employee = {
    "emp_id": 101,
    "name": "Revanth",
    "department": "Data Engineering",
    "salary": 40000
}

print(employee)
```

Output:

```text
{'emp_id': 101, 'name': 'Revanth', 'department': 'Data Engineering', 'salary': 40000}
```

Think of a dictionary like a real-world employee record:

| Key | Value |
|---|---|
| `emp_id` | `101` |
| `name` | `"Revanth"` |
| `department` | `"Data Engineering"` |
| `salary` | `40000` |

Instead of accessing information using a numeric position, we access it using its key.

```python
print(employee["name"])
```

Output:

```text
Revanth
```

---

## 2. Important Characteristics of Dictionaries

| Characteristic | Explanation |
|---|---|
| Key-value pairs | Each item contains a key and a value |
| Ordered | Preserves insertion order in modern Python |
| Mutable | We can add, update and remove items |
| Unique keys | Duplicate keys are not retained |
| Values can repeat | Multiple keys can have the same value |
| Keys must be hashable | Strings, integers and suitable tuples can be keys |
| Values can be any type | Strings, numbers, lists, dictionaries, sets, etc. |

Example:

```python
data = {
    "name": "Python",
    "version": 3,
    "is_popular": True
}

print(data)
```

Output:

```text
{'name': 'Python', 'version': 3, 'is_popular': True}
```

### Duplicate keys

If a dictionary contains the same key more than once, the last value is retained.

```python
employee = {
    "name": "Ravi",
    "name": "Kumar"
}

print(employee)
```

Output:

```text
{'name': 'Kumar'}
```

**Important:** Dictionary keys must be unique, but values do not have to be unique.

---

## 3. Creating Dictionaries

### 3.1 Using curly braces

```python
student = {
    "name": "Arun",
    "age": 24,
    "course": "Python"
}

print(student)
```

Output:

```text
{'name': 'Arun', 'age': 24, 'course': 'Python'}
```

### 3.2 Creating an empty dictionary

```python
employee = {}

print(employee)
print(type(employee))
```

Output:

```text
{}
<class 'dict'>
```

You can also use:

```python
employee = dict()
```

### 3.3 Using the `dict()` constructor

```python
employee = dict(name="Arun", age=25, department="IT")

print(employee)
```

Output:

```text
{'name': 'Arun', 'age': 25, 'department': 'IT'}
```

This syntax requires valid Python identifiers as keyword names and is useful for simple string keys.

### 3.4 Creating a dictionary from a list of pairs

```python
pairs = [
    ("name", "Arun"),
    ("age", 25),
    ("city", "Chennai")
]

employee = dict(pairs)

print(employee)
```

Output:

```text
{'name': 'Arun', 'age': 25, 'city': 'Chennai'}
```

---

## 4. Accessing Dictionary Values

### 4.1 Using square brackets

Syntax:

```python
dictionary[key]
```

Example:

```python
employee = {
    "name": "Arun",
    "age": 25,
    "department": "IT"
}

print(employee["name"])
print(employee["age"])
```

Output:

```text
Arun
25
```

If the key does not exist, square-bracket access raises a `KeyError`.

```python
print(employee["salary"])
```

Error:

```text
KeyError: 'salary'
```

### 4.2 Using `get()`

The `get()` method safely retrieves a value.

```python
employee = {
    "name": "Arun",
    "age": 25
}

print(employee.get("name"))
print(employee.get("salary"))
```

Output:

```text
Arun
None
```

You can provide a default value:

```python
print(employee.get("salary", 0))
```

Output:

```text
0
```

### Difference between square brackets and `get()`

| Method | If key exists | If key is missing |
|---|---|---|
| `employee["name"]` | Returns value | Raises `KeyError` |
| `employee.get("name")` | Returns value | Returns `None` by default |
| `employee.get("salary", 0)` | Returns value | Returns `0` |

**Practical tip:** Use `get()` when a field is optional or may be missing in an API response. Use square brackets when the key is required and a missing key should be treated as an error.

---

## 5. Adding New Key-Value Pairs

Assign a value to a new key.

```python
employee = {
    "name": "Arun",
    "age": 25
}

employee["department"] = "Data Engineering"

print(employee)
```

Output:

```text
{'name': 'Arun', 'age': 25, 'department': 'Data Engineering'}
```

If the key already exists, assignment updates its value rather than adding a duplicate key.

```python
employee["age"] = 26

print(employee)
```

Output:

```text
{'name': 'Arun', 'age': 26, 'department': 'Data Engineering'}
```

---

## 6. Updating Dictionary Values

### 6.1 Update one value

```python
employee = {
    "name": "Arun",
    "salary": 30000
}

employee["salary"] = 35000

print(employee)
```

Output:

```text
{'name': 'Arun', 'salary': 35000}
```

### 6.2 Update multiple values using `update()`

```python
employee = {
    "name": "Arun",
    "salary": 30000
}

employee.update({
    "salary": 35000,
    "department": "IT"
})

print(employee)
```

Output:

```text
{'name': 'Arun', 'salary': 35000, 'department': 'IT'}
```

`update()`:
- Adds new keys.
- Updates existing keys.
- Does not create duplicate keys.

---

## 7. Removing Dictionary Items

### 7.1 `pop()`

Removes a specified key and returns its value.

```python
employee = {
    "name": "Arun",
    "age": 25,
    "department": "IT"
}

removed_value = employee.pop("age")

print("Removed value:", removed_value)
print("Updated dictionary:", employee)
```

Output:

```text
Removed value: 25
Updated dictionary: {'name': 'Arun', 'department': 'IT'}
```

If the key is missing, `pop()` raises `KeyError` unless a default is provided.

```python
result = employee.pop("salary", 0)

print(result)
```

Output:

```text
0
```

### 7.2 `popitem()`

Removes and returns the last inserted key-value pair.

```python
employee = {
    "name": "Arun",
    "age": 25,
    "department": "IT"
}

result = employee.popitem()

print(result)
print(employee)
```

Output:

```text
('department', 'IT')
{'name': 'Arun', 'age': 25}
```

### 7.3 `del`

Deletes a specified key-value pair.

```python
employee = {
    "name": "Arun",
    "age": 25
}

del employee["age"]

print(employee)
```

Output:

```text
{'name': 'Arun'}
```

### 7.4 `clear()`

Removes all dictionary items.

```python
employee = {
    "name": "Arun",
    "age": 25
}

employee.clear()

print(employee)
```

Output:

```text
{}
```

### Removal methods comparison

| Method | Behaviour |
|---|---|
| `pop(key)` | Removes specified key and returns its value |
| `popitem()` | Removes and returns the last inserted pair |
| `del dictionary[key]` | Deletes a specified key |
| `clear()` | Removes all items |

---

## 8. Dictionary Methods: `keys()`, `values()` and `items()`

These three methods are very important.

### 8.1 `keys()`

Returns a view of all dictionary keys.

```python
employee = {
    "name": "Arun",
    "age": 25,
    "department": "IT"
}

print(employee.keys())
```

Output:

```text
dict_keys(['name', 'age', 'department'])
```

### 8.2 `values()`

Returns a view of all values.

```python
print(employee.values())
```

Output:

```text
dict_values(['Arun', 25, 'IT'])
```

### 8.3 `items()`

Returns a view of key-value pairs as tuples.

```python
print(employee.items())
```

Output:

```text
dict_items([('name', 'Arun'), ('age', 25), ('department', 'IT')])
```

### Difference

| Method | Returns |
|---|---|
| `keys()` | Keys |
| `values()` | Values |
| `items()` | Key-value pairs |

These are dynamic view objects, not independent lists. Changes to the dictionary can be reflected in the views.

---

## 9. Iterating Through Dictionaries

### 9.1 Loop through keys

```python
employee = {
    "name": "Arun",
    "age": 25,
    "department": "IT"
}

for key in employee:
    print(key)
```

Output:

```text
name
age
department
```

By default, iterating over a dictionary gives its keys.

### 9.2 Loop through values

```python
for value in employee.values():
    print(value)
```

Output:

```text
Arun
25
IT
```

### 9.3 Loop through keys and values using `items()`

```python
for key, value in employee.items():
    print(key, ":", value)
```

Output:

```text
name : Arun
age : 25
department : IT
```

This is one of the most frequently used dictionary patterns.

---

## 10. Checking Whether a Key Exists

Use `in` to check dictionary keys.

```python
employee = {
    "name": "Arun",
    "age": 25
}

print("name" in employee)
print("salary" in employee)
```

Output:

```text
True
False
```

Use `not in` to check whether a key is absent.

```python
if "salary" not in employee:
    print("Salary is not available")
```

Output:

```text
Salary is not available
```

**Important:** `in` checks keys by default, not values.

```python
print("Arun" in employee)
print("Arun" in employee.values())
```

Output:

```text
False
True
```

---

## 11. Dictionary Length

Use `len()` to count the number of key-value pairs.

```python
employee = {
    "name": "Arun",
    "age": 25,
    "department": "IT"
}

print(len(employee))
```

Output:

```text
3
```

It counts keys/items, not the total number of nested values.

---

## 12. Nested Dictionaries

A dictionary can contain another dictionary as a value.

This is called a **nested dictionary**.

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

### Access nested values

```python
print(employees["emp101"]["name"])
print(employees["emp102"]["department"])
```

Output:

```text
Arun
HR
```

### Update a nested value

```python
employees["emp101"]["department"] = "Data Engineering"

print(employees["emp101"])
```

Output:

```text
{'name': 'Arun', 'department': 'Data Engineering'}
```

### Add a nested field

```python
employees["emp101"]["location"] = "Chennai"

print(employees["emp101"])
```

Output:

```text
{'name': 'Arun', 'department': 'Data Engineering', 'location': 'Chennai'}
```

---

## 13. Dictionaries Containing Lists

A dictionary value can be a list.

```python
employee = {
    "name": "Arun",
    "skills": ["Python", "SQL", "PySpark"]
}

print(employee["skills"])
print(employee["skills"][0])
```

Output:

```text
['Python', 'SQL', 'PySpark']
Python
```

Add another skill:

```python
employee["skills"].append("Azure Data Factory")

print(employee["skills"])
```

Output:

```text
['Python', 'SQL', 'PySpark', 'Azure Data Factory']
```

This combination is useful for storing grouped data.

---

## 14. Dictionaries and JSON

JSON (JavaScript Object Notation) is a common data-interchange format used by APIs and applications.

A JSON object is structurally similar to a Python dictionary.

Example JSON:

```json
{
    "customer_id": 101,
    "customer_name": "Arun",
    "city": "Chennai"
}
```

Equivalent Python dictionary:

```python
customer = {
    "customer_id": 101,
    "customer_name": "Arun",
    "city": "Chennai"
}
```

### Convert Python dictionary into JSON string

Use the `json` module.

```python
import json

customer = {
    "customer_id": 101,
    "customer_name": "Arun",
    "city": "Chennai"
}

json_data = json.dumps(customer)

print(json_data)
print(type(json_data))
```

Output:

```text
{"customer_id": 101, "customer_name": "Arun", "city": "Chennai"}
<class 'str'>
```

### Convert JSON string into a Python dictionary

Use `json.loads()`.

```python
import json

json_data = '{"customer_id": 101, "customer_name": "Arun"}'

customer = json.loads(json_data)

print(customer)
print(type(customer))
print(customer["customer_name"])
```

Output:

```text
{'customer_id': 101, 'customer_name': 'Arun'}
<class 'dict'>
Arun
```

### Important JSON functions

| Function | Purpose |
|---|---|
| `json.dumps()` | Python object to JSON string |
| `json.loads()` | JSON string to Python object |
| `json.dump()` | Write JSON data to a file |
| `json.load()` | Read JSON data from a file |

**Remember:** JSON objects usually become Python dictionaries, while JSON arrays usually become Python lists.

---

## 15. Dictionary Comprehension – Introduction

Dictionary comprehension creates dictionaries using a compact expression.

Syntax:

```python
{key_expression: value_expression for item in iterable}
```

Example:

```python
numbers = [1, 2, 3, 4, 5]

squares = {
    number: number ** 2
    for number in numbers
}

print(squares)
```

Output:

```text
{1: 1, 2: 4, 3: 9, 4: 16, 5: 25}
```

### With a condition

```python
numbers = [1, 2, 3, 4, 5, 6]

even_numbers = {
    number: number ** 2
    for number in numbers
    if number % 2 == 0
}

print(even_numbers)
```

Output:

```text
{2: 4, 4: 16, 6: 36}
```

We will study comprehensions in detail in `06_Comprehensions`.

---

## 16. Dictionary Copying

### 16.1 Assignment does not create an independent copy

```python
original = {"name": "Arun", "age": 25}

copied = original

copied["age"] = 30

print(original)
print(copied)
```

Output:

```text
{'name': 'Arun', 'age': 30}
{'name': 'Arun', 'age': 30}
```

Both variables refer to the same dictionary.

### 16.2 Shallow copy using `copy()`

```python
original = {"name": "Arun", "age": 25}

copied = original.copy()

copied["age"] = 30

print(original)
print(copied)
```

Output:

```text
{'name': 'Arun', 'age': 25}
{'name': 'Arun', 'age': 30}
```

The outer dictionaries are separate.

**Important:** A shallow copy does not recursively copy nested mutable objects.

```python
original = {
    "name": "Arun",
    "skills": ["Python", "SQL"]
}

copied = original.copy()

copied["skills"].append("PySpark")

print(original["skills"])
print(copied["skills"])
```

Output:

```text
['Python', 'SQL', 'PySpark']
['Python', 'SQL', 'PySpark']
```

Both dictionaries still refer to the same nested list.

### 16.3 Deep copy

Use `deepcopy()` from the `copy` module to recursively copy nested objects.

```python
import copy

original = {
    "name": "Arun",
    "skills": ["Python", "SQL"]
}

copied = copy.deepcopy(original)

copied["skills"].append("PySpark")

print(original["skills"])
print(copied["skills"])
```

Output:

```text
['Python', 'SQL']
['Python', 'SQL', 'PySpark']
```

---

## 17. Useful Dictionary Methods

| Method | Purpose |
|---|---|
| `get(key)` | Retrieve a value safely |
| `keys()` | Return a view of keys |
| `values()` | Return a view of values |
| `items()` | Return a view of key-value pairs |
| `update()` | Add or update multiple items |
| `pop(key)` | Remove a specified key |
| `popitem()` | Remove the last inserted pair |
| `setdefault()` | Return a value; insert a default if key is absent |
| `copy()` | Create a shallow copy |
| `clear()` | Remove all items |
| `fromkeys()` | Create a dictionary using specified keys and a shared initial value |

### `setdefault()`

```python
employee = {
    "name": "Arun"
}

result = employee.setdefault("department", "IT")

print(result)
print(employee)
```

Output:

```text
IT
{'name': 'Arun', 'department': 'IT'}
```

If the key already exists, its existing value is returned and not overwritten.

```python
employee.setdefault("name", "Ravi")

print(employee["name"])
```

Output:

```text
Arun
```

### `fromkeys()`

```python
columns = ["id", "name", "city"]

data = dict.fromkeys(columns, None)

print(data)
```

Output:

```text
{'id': None, 'name': None, 'city': None}
```

**Important:** If the shared initial value is mutable, such as a list, every key refers to the same list. Use a comprehension when you need separate lists.

```python
columns = ["id", "name"]

data = {column: [] for column in columns}
```

---

## 18. Dictionary Keys and Hashability

Dictionary keys must be hashable.

Valid examples:

```python
data = {
    "name": "Arun",
    101: "Employee ID",
    (10, 20): "Coordinates"
}

print(data)
```

Lists and dictionaries cannot be used as keys because they are mutable and unhashable.

Incorrect:

```python
data = {
    ["name"]: "Arun"
}
```

This raises:

```text
TypeError: unhashable type: 'list'
```

A tuple can be a key only when all of its elements are hashable.

---

## 19. List vs Tuple vs Set vs Dictionary

| Feature | List | Tuple | Set | Dictionary |
|---|---|---|---|---|
| Syntax | `[ ]` | `( )` | `{ }` | `{key: value}` |
| Stores | Values | Values | Unique values | Key-value pairs |
| Ordered | Yes | Yes | No guaranteed order | Yes |
| Mutable | Yes | No | Yes | Yes |
| Duplicates | Allowed | Allowed | Not retained | Keys are unique |
| Indexing | Yes | Yes | No | Access by key |
| Main use | Changing ordered collection | Fixed ordered collection | Unique elements | Key-value lookup |

---

## 20. Data Engineering Use Cases

### 20.1 API response processing

APIs often return JSON objects. Python's JSON parser converts JSON objects into dictionaries.

```python
import json

api_response = '''
{
    "customer_id": 101,
    "customer_name": "Arun",
    "city": "Chennai",
    "status": "active"
}
'''

customer = json.loads(api_response)

print(customer["customer_id"])
print(customer["customer_name"])
```

Output:

```text
101
Arun
```

### 20.2 Pipeline configuration

Dictionaries can store pipeline configuration values.

```python
pipeline_config = {
    "pipeline_name": "CUSTOMER_LOAD",
    "source": "POSTGRES",
    "target": "AZURE_SQL",
    "load_type": "INCREMENTAL",
    "is_active": True
}

print(pipeline_config["pipeline_name"])
print(pipeline_config["load_type"])
```

Output:

```text
CUSTOMER_LOAD
INCREMENTAL
```

### 20.3 Column mapping

```python
column_mapping = {
    "CUST_ID": "customer_id",
    "CUST_NAME": "customer_name",
    "CITY": "customer_city"
}

source_column = "CUST_NAME"

target_column = column_mapping.get(source_column)

print(target_column)
```

Output:

```text
customer_name
```

### 20.4 Count record occurrences

```python
customer_ids = [101, 102, 101, 103, 102, 101]

counts = {}

for customer_id in customer_ids:
    counts[customer_id] = counts.get(customer_id, 0) + 1

print(counts)
```

Output:

```text
{101: 3, 102: 2, 103: 1}
```

This pattern is useful for basic frequency counting. For production-scale aggregation, use SQL or distributed processing when appropriate.

### 20.5 Group records by department

```python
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

print(grouped)
```

Output:

```text
{'IT': ['Arun', 'Kumar'], 'HR': ['Ravi']}
```

### 20.6 Handle optional API fields

```python
api_record = {
    "customer_id": 101,
    "customer_name": "Arun"
}

email = api_record.get("email", "Not Provided")

print(email)
```

Output:

```text
Not Provided
```

This avoids a `KeyError` when an optional field is absent.

### 20.7 Flatten a simple nested dictionary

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

Output:

```text
{'customer_id': 101, 'name': 'Arun', 'city': 'Chennai'}
```

This is a simple example of extracting nested API fields into a flat record.

---

## 21. Time Complexity

Average-case time complexity for common dictionary operations:

| Operation | Average time complexity |
|---|---|
| Access by key | O(1) |
| Insert a key-value pair | O(1) |
| Update a key | O(1) |
| Delete a key | O(1) |
| Membership check by key | O(1) |
| Iterate through dictionary | O(n) |
| Copy dictionary | O(n) |

These are average-case descriptions. Hash collisions and implementation details can affect performance.

---

## 22. Common Mistakes

### Mistake 1: Accessing a missing key using square brackets

```python
employee = {"name": "Arun"}

print(employee["salary"])
```

Raises `KeyError`.

Use `get()` if the key is optional:

```python
print(employee.get("salary", 0))
```

Output:

```text
0
```

### Mistake 2: Confusing keys and values

```python
employee = {"name": "Arun"}

print("Arun" in employee)
```

Output:

```text
False
```

This checks keys. To check values:

```python
print("Arun" in employee.values())
```

Output:

```text
True
```

### Mistake 3: Using a list as a dictionary key

Lists are unhashable. Use an immutable, hashable key instead.

### Mistake 4: Confusing `keys()`, `values()` and `items()`

- `keys()` returns keys.
- `values()` returns values.
- `items()` returns key-value pairs.

### Mistake 5: Assuming assignment creates a copy

```python
a = {"x": 10}
b = a
```

Both names refer to the same dictionary. Use `copy()` or `deepcopy()` when an independent copy is required.

### Mistake 6: Assuming `update()` creates a new dictionary

`update()` modifies the original dictionary and returns `None`.

```python
data = {"a": 1}

result = data.update({"b": 2
