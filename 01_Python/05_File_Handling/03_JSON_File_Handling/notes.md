# Python File Handling – JSON Files

## 1. What Is JSON?

JSON stands for JavaScript Object Notation.

It is a lightweight data-interchange format used to store and exchange structured data.

Example:

```json
{
    "employee_id": 101,
    "name": "Revanth",
    "role": "Data Engineer",
    "skills": ["Python", "SQL", "PySpark"]
}
```

JSON is widely used in:
- REST APIs.
- Application configuration.
- Data exchange.
- Cloud services.
- ETL pipeline configuration.
- Metadata storage.

## 2. Python json Module

Python provides a built-in `json` module.

```python
import json
```

No separate installation is required.

## 3. JSON and Python Data Types

| JSON type | Python type |
|---|---|
| Object | Dictionary |
| Array | List |
| String | String |
| Number | Integer or float |
| true | `True` |
| false | `False` |
| null | `None` |

JSON objects map to Python dictionaries, and JSON arrays map to Python lists.

## 4. json.load()

`json.load()` reads JSON data from a file and converts it into a Python object.

Example `employee.json`:

```json
{
    "id": 101,
    "name": "Rahul",
    "department": "IT"
}
```

Python:

```python
import json

with open("employee.json", "r", encoding="utf-8") as file:
    data = json.load(file)

print(data)
print(data["name"])
```

## 5. json.loads()

`json.loads()` converts a JSON string into a Python object.

```python
import json

json_data = '{"id": 101, "name": "Rahul"}'

data = json.loads(json_data)

print(data["name"])
```

Remember:
- `load()` – Reads from a file object.
- `loads()` – Reads from a string.

## 6. json.dump()

`json.dump()` writes a Python object into a JSON file.

```python
import json

employee = {
    "id": 101,
    "name": "Rahul",
    "department": "IT"
}

with open("employee.json", "w", encoding="utf-8") as file:
    json.dump(employee, file, indent=4)
```

`indent=4` makes the output easier to read.

## 7. json.dumps()

`json.dumps()` converts a Python object into a JSON string.

```python
import json

employee = {
    "id": 101,
    "name": "Rahul"
}

json_string = json.dumps(employee)

print(json_string)
```

Remember:
- `dump()` – Python object to JSON file.
- `dumps()` – Python object to JSON string.

## 8. Handling Nested JSON

JSON supports nested objects and arrays.

```json
{
    "order_id": 501,
    "customer": {
        "name": "Rahul",
        "city": "Chennai"
    },
    "items": [
        {
            "product": "Laptop",
            "amount": 50000
        },
        {
            "product": "Mouse",
            "amount": 1000
        }
    ]
}
```

Read nested values:

```python
print(data["customer"]["city"])
print(data["items"][0]["product"])
```

## 9. API Response Processing

Many REST APIs return JSON responses.

Example:

```python
api_response = {
    "status": "success",
    "data": [
        {"id": 101, "name": "Rahul"},
        {"id": 102, "name": "Revanth"}
    ]
}
```

Access records:

```python
for record in api_response["data"]:
    print(record["name"])
```

## 10. JSON Formatting

Useful parameters:

- `indent`: Pretty-print indentation.
- `sort_keys=True`: Sort dictionary keys in output.
- `ensure_ascii=False`: Preserve non-ASCII characters rather than escaping them.
- `separators`: Customize separators.

Example:

```python
json.dumps(data, indent=4, sort_keys=True)
```

## 11. Handling JSON Errors

Invalid JSON can raise `json.JSONDecodeError`.

```python
import json

try:
    data = json.loads('{"id": 101,}')
except json.JSONDecodeError as error:
    print("Invalid JSON")
```

## 12. Important Difference: JSON vs Python Dictionary

A Python dictionary is a Python data structure.

JSON is a text-based data format.

Example:

Python dictionary:

```python
data = {"id": 101, "active": True}
```

JSON text:

```json
{"id": 101, "active": true}
```

Notice:
- JSON uses `true`, while Python uses `True`.
- JSON uses `null`, while Python uses `None`.

## 13. Data Engineering Example – Pipeline Configuration

```python
import json

config = {
    "pipeline": "Sales_Load",
    "source": "PostgreSQL",
    "target": "Azure SQL",
    "batch_size": 1000,
    "load_type": "incremental"
}

with open("pipeline_config.json", "w", encoding="utf-8") as file:
    json.dump(config, file, indent=4)
```

## 14. Common Mistakes

1. Confusing `load()` with `loads()`.
2. Confusing `dump()` with `dumps()`.
3. Using single quotes around JSON property names in manually written JSON.
4. Using Python `True` instead of JSON `true` in raw JSON text.
5. Trying to serialize unsupported custom Python objects without conversion.
6. Assuming every API response has the same structure.
7. Ignoring missing or optional fields in nested JSON.

## 15. Interview Questions and Answers

### Q1. What is JSON?

A lightweight text-based format used to represent and exchange structured data.

### Q2. Which Python module handles JSON?

The built-in `json` module.

### Q3. What is json.load()?

It reads JSON from a file object and converts it into Python objects.

### Q4. What is json.loads()?

It converts a JSON string into Python objects.

### Q5. What is json.dump()?

It writes a Python object to a JSON file.

### Q6. What is json.dumps()?

It converts a Python object into a JSON string.

### Q7. Difference between load and loads?

`load()` reads from a file; `loads()` reads from a string.

### Q8. Difference between dump and dumps?

`dump()` writes to a file; `dumps()` returns a string.

### Q9. What is a nested JSON?

JSON containing nested objects or arrays.

### Q10. What is JSONDecodeError?

An exception raised when JSON text cannot be decoded because it is invalid.

### Q11. How is JSON used in Data Engineering?

For API responses, configuration files, metadata and structured data exchange.

### Q12. Difference between JSON and a dictionary?

JSON is a text data format; a dictionary is a Python data structure.

### Q13. What is indent in json.dump()?

It controls indentation to make JSON output readable.

### Q14. How do you handle optional JSON fields?

Use dictionary methods such as `get()` and validate required fields before processing.

## Quick Revision

- `json.load()` – File to Python.
- `json.loads()` – String to Python.
- `json.dump()` – Python to file.
- `json.dumps()` – Python to string.
- `JSONDecodeError` – Invalid JSON.
- Dictionary – JSON object representation in Python.
- List – JSON array representation in Python.
