# JSON File Handling – Practice Questions and Solutions

## Beginner Questions

### Q1. Convert a dictionary into a JSON string.

```python
import json

data = {
    "id": 101,
    "name": "Rahul"
}

result = json.dumps(data)

print(result)
```

Output:

```text
{"id": 101, "name": "Rahul"}
```

### Q2. Convert a JSON string into a dictionary.

```python
import json

json_string = '{"id": 101, "name": "Rahul"}'

data = json.loads(json_string)

print(data["name"])
```

Output:

```text
Rahul
```

### Q3. Write a dictionary to a JSON file.

```python
import json

data = {
    "id": 101,
    "name": "Revanth"
}

with open("employee.json", "w", encoding="utf-8") as file:
    json.dump(data, file, indent=4)

print("JSON created")
```

Output:

```text
JSON created
```

### Q4. Read a JSON file.

```python
import json

with open("employee.json", "r", encoding="utf-8") as file:
    data = json.load(file)

print(data["name"])
```

Output:

```text
Revanth
```

### Q5. Access nested JSON values.

```python
data = {
    "customer": {
        "name": "Rahul",
        "city": "Chennai"
    }
}

print(data["customer"]["city"])
```

Output:

```text
Chennai
```

## Intermediate Questions

### Q6. Calculate total amount from nested JSON.

```python
data = {
    "items": [
        {"amount": 1000},
        {"amount": 2000},
        {"amount": 3000}
    ]
}

total = 0

for item in data["items"]:
    total += item["amount"]

print(total)
```

Output:

```text
6000
```

### Q7. Handle missing JSON fields.

```python
customer = {
    "id": 101,
    "name": "Rahul"
}

print(customer.get("city", "Unknown"))
```

Output:

```text
Unknown
```

### Q8. Handle invalid JSON.

```python
import json

try:
    data = json.loads('{"id": 101,}')
except json.JSONDecodeError:
    print("Invalid JSON")
```

Output:

```text
Invalid JSON
```

### Q9. Extract names from API response JSON.

```python
response = {
    "data": [
        {"id": 101, "name": "Rahul"},
        {"id": 102, "name": "Revanth"}
    ]
}

for record in response["data"]:
    print(record["name"])
```

Output:

```text
Rahul
Revanth
```

### Q10. Convert names into uppercase.

```python
response = {
    "data": [
        {"id": 101, "name": "rahul"},
        {"id": 102, "name": "revanth"}
    ]
}

names = [
    record["name"].upper()
    for record in response["data"]
]

print(names)
```

Output:

```text
['RAHUL', 'REVANTH']
```

## Data Engineering Questions

### Q11. Read pipeline configuration from JSON.

Assume `config.json` contains:

```json
{
    "source": "PostgreSQL",
    "target": "Azure SQL",
    "batch_size": 1000
}
```

```python
import json

with open("config.json", "r", encoding="utf-8") as file:
    config = json.load(file)

print(config["source"])
print(config["target"])
print(config["batch_size"])
```

Output:

```text
PostgreSQL
Azure SQL
1000
```

### Q12. Validate required fields.

```python
record = {
    "id": 101,
    "name": "Rahul"
}

required = ["id", "name", "department"]

missing = [
    field for field in required
    if field not in record
]

print(missing)
```

Output:

```text
['department']
```

### Q13. Calculate order totals.

```python
orders = {
    "data": [
        {"order_id": 1, "amount": 1000},
        {"order_id": 2, "amount": 2000},
        {"order_id": 3, "amount": 3000}
    ]
}

total = sum(
    record["amount"]
    for record in orders["data"]
)

print(total)
```

Output:

```text
6000
```

### Q14. Flatten nested API records.

```python
response = {
    "data": [
        {
            "id": 101,
            "customer": {
                "name": "Rahul",
                "city": "Chennai"
            }
        }
    ]
}

result = []

for record in response["data"]:
    result.append({
        "id": record["id"],
        "customer_name": record["customer"]["name"],
        "city": record["customer"]["city"]
    })

print(result)
```

Output:

```text
[{'id': 101, 'customer_name': 'Rahul', 'city': 'Chennai'}]
```

## Interview Questions and Answers

1. **What is JSON?**  
   A lightweight text-based data-interchange format.

2. **Which module handles JSON?**  
   Python's built-in `json` module.

3. **What is json.load()?**  
   Reads JSON from a file object.

4. **What is json.loads()?**  
   Converts a JSON string into Python objects.

5. **What is json.dump()?**  
   Writes a Python object to a JSON file.

6. **What is json.dumps()?**  
   Converts a Python object to a JSON string.

7. **Difference between load and loads?**  
   File input versus string input.

8. **Difference between dump and dumps?**  
   File output versus string output.

9. **What is nested JSON?**  
   JSON containing nested objects and arrays.

10. **What is JSONDecodeError?**  
    An exception raised when JSON decoding fails.

11. **How do you handle optional fields?**  
    Use `dict.get()` and validate required fields.

12. **How is JSON used in Data Engineering?**  
    API ingestion, configuration management, metadata and structured data exchange.

13. **What is the difference between JSON and a dictionary?**  
    JSON is a text format; a dictionary is a Python object.

14. **How do you make JSON readable?**  
    Use `indent` in `json.dump()` or `json.dumps()`.

## Revision Challenge

Given API-style JSON data:
- Extract customer ID and name.
- Skip records without an ID.
- Convert names to uppercase.
- Create a new list of clean records.

Expected output:

```text
[{'customer_id': 101, 'name': 'RAHUL'}]
```

Solution:

```python
response = {
    "data": [
        {"id": 101, "name": "rahul"},
        {"id": None, "name": "invalid"}
    ]
}

clean_records = []

for record in response["data"]:
    if record.get("id") is not None:
        clean_records.append({
            "customer_id": record["id"],
            "name": record["name"].upper()
        })

print(clean_records)
```
