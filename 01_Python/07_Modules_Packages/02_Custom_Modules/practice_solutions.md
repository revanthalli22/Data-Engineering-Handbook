# Custom Modules – Practice Solutions

## Q1. Create a function that adds two numbers.

```python
def add(a, b):
    return a + b

print(add(10, 20))
```

Output:
```text
30
```

## Q2. Create a reusable function to count records.

```python
def count_records(records):
    return len(records)

print(count_records([101, 102, 103]))
```

Output:
```text
3
```

## Q3. Create a function that validates whether a record contains an ID.

```python
def validate_record(record):
    return "id" in record and record["id"] is not None

print(validate_record({"id": 101}))
print(validate_record({"name": "Ravi"}))
```

Output:
```text
True
False
```

## Q4. Create a function to calculate the total batch count.

```python
def total_batches(counts):
    return sum(counts)

print(total_batches([100, 200, 300]))
```

Output:
```text
600
```

## Q5. Create a function to convert a name to uppercase.

```python
def format_name(name):
    return name.strip().upper()

print(format_name(" ravi "))
```

Output:
```text
RAVI
```

## Q6. Create a function to filter SUCCESS records.

```python
def filter_success(records):
    return [row for row in records if row["status"] == "SUCCESS"]

records = [
    {"id": 1, "status": "SUCCESS"},
    {"id": 2, "status": "FAILED"}
]

print(filter_success(records))
```

Output:
```text
[{'id': 1, 'status': 'SUCCESS'}]
```

## Q7. Create a function to calculate success percentage.

```python
def success_percentage(success, total):
    if total == 0:
        return 0

    return success / total * 100

print(success_percentage(80, 100))
```

Output:
```text
80.0
```

## Q8. Create a function that returns duplicate values.

```python
def duplicates(values):
    seen = set()
    result = set()

    for value in values:
        if value in seen:
            result.add(value)
        else:
            seen.add(value)

    return sorted(result)

print(duplicates([1, 2, 3, 2, 1]))
```

Output:
```text
[1, 2]
```

## Q9. Create a function to check required columns.

```python
def check_columns(actual, required):
    return all(column in actual for column in required)

print(check_columns(
    ["id", "name", "city"],
    ["id", "name"]
))
```

Output:
```text
True
```

## Q10. Create a function that returns a formatted customer record.

```python
def transform_customer(record):
    return {
        "id": record["id"],
        "name": record["name"].strip().upper()
    }

print(transform_customer({"id": 1, "name": " ravi "}))
```

Output:
```text
{'id': 1, 'name': 'RAVI'}
```

## Q11. Explain what happens when a custom module is imported.

```python
# data_utils.py
print("Module loaded")

def greet():
    print("Hello")
```

If another file executes `import data_utils`, the output is:

```text
Module loaded
```

The top-level print statement executes when the module is first imported.

## Q12. Write a main guard.

```python
def main():
    print("Pipeline started")

if __name__ == "__main__":
    main()
```

Output when run directly:
```text
Pipeline started
```

When imported, `main()` is not automatically called.

## Q13. Create two separate files to demonstrate custom imports.

File: `calculator.py`

```python
def add(a, b):
    return a + b
```

File: `main.py`

```python
import calculator

print(calculator.add(5, 7))
```

Output:
```text
12
```

Both files should be in the same directory for this simple example.

## Q14. Create a reusable function to identify null fields.

```python
def null_fields(record):
    return [
        key for key, value in record.items()
        if value is None
    ]

print(null_fields({"id": 1, "name": None, "city": "Chennai"}))
```

Output:
```text
['name']
```

## Q15. Create a function to add load metadata without modifying the original record.

```python
def add_metadata(record, load_date):
    new_record = record.copy()
    new_record["load_date"] = load_date
    return new_record

original = {"id": 101}

result = add_metadata(original, "2026-12-03")

print(result)
print(original)
```

Output:
```text
{'id': 101, 'load_date': '2026-12-03'}
{'id': 101}
```
